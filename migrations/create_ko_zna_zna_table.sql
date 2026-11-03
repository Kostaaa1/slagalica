CREATE TABLE IF NOT EXISTS episodes (
	id int primary key,
	cyclus_no int,
	cyclus_show_no int,
	show_no int,
	aired_at int,
	duration_ms int,
	title text,
	host_name text,
	blue_player_name text,
	red_player_name text,
	created_at timestamptz default now()
)

CREATE TABLE IF NOT EXISTS game_ko_zna_zna (
	episode_id int references episodes(id),
	start_frame_msec int,
	end_frame_msec int,
	rounds json
)