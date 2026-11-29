EVENTS = {}


EVENTS.NIS_Opening = function()
    W40k_Letterbox(true, 0)
	Fade_Start(2, false)
	Util_MissionTitle("BERKYT")
	FOW_RevealAll()

	-- code here

	CTRL.W40k_Letterbox(false, 2)
	FOW_Reset()
end
