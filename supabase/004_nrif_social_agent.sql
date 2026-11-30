-- Form145Form146 social agent: post queue, approval, publishing log. Safe to re-run.
create table if not exists public.nrif_social_posts (
  id uuid primary key default gen_random_uuid(),
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  scheduled_at timestamptz not null,
  platforms text[] not null default array['facebook','instagram'],
  kind text not null default 'image' check (kind in ('image','reel','text')),
  title text,
  caption text not null check (char_length(caption) <= 2200),
  link text,
  image_url text,
  video_url text,
  source text,
  status text not null default 'draft' check (status in ('draft','approved','rejected','publishing','published','failed')),
  approved_by text,
  approved_at timestamptz,
  published_at timestamptz,
  fb_post_id text,
  ig_media_id text,
  ig_container_id text,
  error text,
  metrics jsonb
);
create index if not exists nrif_social_posts_sched_idx on public.nrif_social_posts (status, scheduled_at);
alter table public.nrif_social_posts enable row level security;
drop policy if exists nrif_social_staff_all on public.nrif_social_posts;
create policy nrif_social_staff_all on public.nrif_social_posts for all to authenticated
  using (public.nrif_is_staff()) with check (public.nrif_is_staff());
grant select, insert, update, delete on public.nrif_social_posts to authenticated;
grant select, insert, update, delete on public.nrif_social_posts to service_role;
drop trigger if exists nrif_social_touch on public.nrif_social_posts;
create trigger nrif_social_touch before update on public.nrif_social_posts for each row execute function public.nrif_touch();

-- Public bucket for post images and reels (Instagram needs a public URL to fetch them)
insert into storage.buckets (id, name, public, file_size_limit, allowed_mime_types)
values ('nrif-social', 'nrif-social', true, 52428800, array['image/png','image/jpeg','video/mp4'])
on conflict (id) do update set public = true, file_size_limit = excluded.file_size_limit, allowed_mime_types = excluded.allowed_mime_types;
drop policy if exists nrif_social_staff_upload on storage.objects;
create policy nrif_social_staff_upload on storage.objects for insert to authenticated
  with check (bucket_id = 'nrif-social' and public.nrif_is_staff());

-- Key the weekly content job uses to hand posts to the queue
insert into public.nrif_agent_config (key, value) values ('intake_key', encode(extensions.gen_random_bytes(24), 'hex'))
  on conflict (key) do nothing;
-- Meta (Facebook Page + Instagram) access: filled in once the Meta app is set up
-- insert into public.nrif_agent_config (key, value) values ('meta_page_id','...'),('meta_ig_user_id','...'),('meta_page_token','...')
--   on conflict (key) do update set value = excluded.value;
