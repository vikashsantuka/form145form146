-- Form145Form146: email info@ on every new website enquiry.
-- Paste into Supabase > NRI360 project > SQL Editor > New query, then click Run.
alter table public.nrif_leads add column if not exists notified_at timestamptz;

create or replace function public.nrif_notify_new_lead() returns trigger
language plpgsql security definer set search_path = public, extensions, net as $$
begin
  perform net.http_post(
    url := 'https://wgleiobzdkkckkpucvbm.supabase.co/functions/v1/nrif-lead-notify',
    body := jsonb_build_object('id', new.id),
    headers := '{"Content-Type":"application/json"}'::jsonb,
    timeout_milliseconds := 10000);
  return new;
exception when others then
  return new; -- never block a lead from being saved
end $$;
revoke execute on function public.nrif_notify_new_lead() from public, anon, authenticated;

drop trigger if exists nrif_leads_notify on public.nrif_leads;
create trigger nrif_leads_notify after insert on public.nrif_leads
for each row execute function public.nrif_notify_new_lead();
grant select, update on public.nrif_leads to service_role;
