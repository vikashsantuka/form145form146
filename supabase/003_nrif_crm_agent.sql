-- Form145Form146 CRM agent: assignment, activity log, reminders, scheduled jobs.
-- Applied to Supabase project NRI360. Safe to re-run.

-- Team: who gets leads
alter table public.nrif_staff add column if not exists active boolean not null default true;
alter table public.nrif_staff add column if not exists takes_leads boolean not null default true;
alter table public.nrif_staff add column if not exists takes_bank_leads boolean not null default false;
alter table public.nrif_staff add column if not exists phone text;
alter table public.nrif_staff add column if not exists last_assigned_at timestamptz;
update public.nrif_staff set takes_bank_leads = true where role = 'admin' and not exists (select 1 from public.nrif_staff where takes_bank_leads);

-- Lead fields the agent maintains
alter table public.nrif_leads add column if not exists owner_email text;
alter table public.nrif_leads add column if not exists acked_at timestamptz;
alter table public.nrif_leads add column if not exists stage_changed_at timestamptz;
alter table public.nrif_leads add column if not exists escalation_level smallint not null default 0;
alter table public.nrif_leads add column if not exists last_escalated_at timestamptz;
alter table public.nrif_leads add column if not exists doc_nudges smallint not null default 0;
alter table public.nrif_leads add column if not exists last_nudge_at timestamptz;
alter table public.nrif_leads add column if not exists ai_suggestion text;
alter table public.nrif_leads add column if not exists auto_email_opt_out boolean not null default false;
update public.nrif_leads set stage_changed_at = coalesce(stage_changed_at, updated_at, created_at);

-- Keep the public insert policy strict: the website can't set agent fields
drop policy if exists nrif_leads_public_insert on public.nrif_leads;
create policy nrif_leads_public_insert on public.nrif_leads for insert to anon, authenticated
  with check (stage = 'new' and owner is null and owner_email is null and notes is null and fee_quoted is null
              and remittance_amount_inr is null and next_follow_up is null and acked_at is null and ai_suggestion is null);

-- Stage change bookkeeping: new stage restarts the nudge/escalation counters
create or replace function public.nrif_stage_touch() returns trigger language plpgsql set search_path = '' as $$
begin
  if tg_op = 'INSERT' then
    new.stage_changed_at = now();
  elsif new.stage is distinct from old.stage then
    new.stage_changed_at = now();
    new.doc_nudges = 0;
    new.last_nudge_at = null;
    new.escalation_level = 0;
  end if;
  return new;
end $$;
drop trigger if exists nrif_leads_stage_touch on public.nrif_leads;
create trigger nrif_leads_stage_touch before insert or update on public.nrif_leads
for each row execute function public.nrif_stage_touch();

-- Activity log: every automatic message and assignment
create table if not exists public.nrif_lead_events (
  id bigint generated always as identity primary key,
  at timestamptz not null default now(),
  lead_id uuid references public.nrif_leads(id) on delete cascade,
  kind text not null,
  detail jsonb
);
create index if not exists nrif_lead_events_lead_idx on public.nrif_lead_events (lead_id, at desc);
create index if not exists nrif_lead_events_kind_idx on public.nrif_lead_events (kind, at desc);
alter table public.nrif_lead_events enable row level security;
drop policy if exists nrif_events_staff_read on public.nrif_lead_events;
create policy nrif_events_staff_read on public.nrif_lead_events for select to authenticated using (public.nrif_is_staff());
grant select on public.nrif_lead_events to authenticated;

-- Staff admins can manage the team list from the CRM
create or replace function public.nrif_is_admin()
returns boolean language sql stable security definer set search_path = '' as $$
  select exists (select 1 from public.nrif_staff s where lower(s.email) = lower(coalesce(auth.jwt() ->> 'email', '')) and s.role = 'admin');
$$;
revoke all on function public.nrif_is_admin() from public;
grant execute on function public.nrif_is_admin() to authenticated;
drop policy if exists nrif_staff_admin_write on public.nrif_staff;
create policy nrif_staff_admin_write on public.nrif_staff for all to authenticated
  using (public.nrif_is_admin()) with check (public.nrif_is_admin());
grant insert, update, delete on public.nrif_staff to authenticated;

-- Private config read only by the edge function (service role). No policies = no public access.
create table if not exists public.nrif_agent_config (key text primary key, value text not null);
alter table public.nrif_agent_config enable row level security;
revoke all on public.nrif_agent_config from anon, authenticated;
insert into public.nrif_agent_config (key, value) values ('agent_key', encode(extensions.gen_random_bytes(24), 'hex'))
  on conflict (key) do nothing;

-- Run the agent every 15 minutes
create extension if not exists pg_cron;
select cron.unschedule('nrif-agent-tick') where exists (select 1 from cron.job where jobname = 'nrif-agent-tick');
select cron.schedule('nrif-agent-tick', '*/15 * * * *', $cron$
  select net.http_post(
    url := 'https://wgleiobzdkkckkpucvbm.supabase.co/functions/v1/nrif-lead-notify',
    body := jsonb_build_object('job', 'tick', 'key', (select value from public.nrif_agent_config where key = 'agent_key')),
    headers := '{"Content-Type":"application/json"}'::jsonb,
    timeout_milliseconds := 60000);
$cron$);

-- The edge function uses the service role: give it access to the agent tables
grant select, insert, update, delete on public.nrif_staff, public.nrif_lead_events, public.nrif_agent_config, public.nrif_leads to service_role;
grant usage, select on all sequences in schema public to service_role;
