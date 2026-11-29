import("ScarUtil.scar")
import("WXPScarUtil.scar")


function OnGameSetup()
	-- code here
end


function OnInit()
	Rule_SetupMusicPlaylist()
	Fade_Start(2, true)
    Util_StartNIS(EVENTS.NIS_Opening)
	Fade_Start(2, true)
	-- code here
end


function Rule_SetupMusicPlaylist()
	t_music = {"MU_IG_THEME_Nightbringer", "MU_IG_STR_Necron", "MU_IG_STR_Necron_perc", "MU_IG_STR_Necron_perc_brass", "MU_IG_STR_Necron_perc_str"}
	Playlist_Manager(PC_Music, t_music, true, true , {20, 40})
	t_ambient_sound = {"Snowy_wind_1"}
	Playlist_Manager(PC_Ambient, t_ambient_sound, true, true , {2, 4})
end


Scar_AddInit(OnInit)
