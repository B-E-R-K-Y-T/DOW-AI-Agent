Function List

**Balance**  
---  
**Functions**  
  
SGroupID Balance_CreateSquadsAtMarkerByResource( PlayerID playerId, String
squadgroupName, String squadBlueprint, Table load_out_table, String
markername, Float requisition_amount, Float power_amount )  
---  
|  Creates the maximum number of squads of this loadout given the resources at
a marker position and adds them to a squadgroup. The squadgroup will be
created if it doesnt exist.  Loadout will be clipped to unitMin and unitMax
from the squad blueprint.  
| _Source:_[[BalanceTool.scar
(32)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/BalanceTool.scar)  
  
Void Balance_SetInit( LuaFunction func )  
---  
|  Set the Lua Function used to initialize each Balance Tool iteration.  The
function is used to set up the forces that will battle  
| _Source:_[[BalanceTool.scar
(365)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/BalanceTool.scar)  
  
**Camera**  
---  
**Functions**  
  
Void Camera_FocusOnTargetMarker( String markername, Real secs )  
---  
|  Focus the camera on a named marker.  This function can be called through a
CTRL object in NISlets.  
| _Source:_[[Camera.scar
(14)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Camera.scar)  
  
Void CameraShake_Large( ScarPosition epicentre, Real duration )  
---  
|  Trigger a crazy big camera shake  
| _Source:_[[CameraShake.scar
(42)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/CameraShake.scar)  
  
Void CameraShake_Medium( ScarPosition epicentre, Real duration )  
---  
|  Trigger a regular camera shake  
| _Source:_[[CameraShake.scar
(29)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/CameraShake.scar)  
  
Void CameraShake_Small( ScarPosition epicentre, Real duration )  
---  
|  Trigger a small camera shake  
| _Source:_[[CameraShake.scar
(16)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/CameraShake.scar)  
  
**Command**  
---  
**Functions**  
  
Void Cmd_AttachSquads( String sgroupname, String sgroupnameAttachee )  
---  
|  Attach the squad from sgroupnameAttachee to sgroupname. Both SGroups must
contain only one squad.  
| _Source:_[[Command.scar
(394)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Void Cmd_AttackEGroup( String sourcesquadgroup, String targetentitygroup )  
---  
|  Order a squad group to attack another squad group. This function should
track the target squad groups position.  The source squads will not stop
moving until they reach the targeted squad group.  
| _Source:_[[Command.scar
(153)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Void Cmd_AttackGroundMarker( String sgroupname, String markername )  
---  
|  Order a squad group to ground attack a marker position.  
| _Source:_[[Command.scar
(188)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Void Cmd_AttackGroundPos( String sgroupname, Position targetposition )  
---  
|  Order a squad group to ground attack a position.  
| _Source:_[[Command.scar
(171)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Void Cmd_AttackMoveMarker( String sgroupname, String markername )  
---  
|  Order a squad group to ground move to a marker position.  
| _Source:_[[Command.scar
(212)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Void Cmd_AttackMovePos( String sgroupname, Position targetposition )  
---  
|  Order a squad group to attack move to a position.  
| _Source:_[[Command.scar
(195)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Void Cmd_AttackSGroup( String sourcesquadgroup, String targetsquadgroup )  
---  
|  Order a squad group to attack another squad group. This function should
track the target squad groups position.  The source squads will not stop
moving until they reach the targeted squad group.  
| _Source:_[[Command.scar
(133)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Void Cmd_Capture( String sgroupname, String egroupname )  
---  
|  Command an sgroup of units to capture an egroup of strategic points  
| _Source:_[[Command.scar
(671)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Boolean Cmd_CastAbilityMarker( String sgroupname, String abilityname,
ScarPosition targetpos )  
---  
|  Checks the sgroup for an entity that can cast the ability and casts it on
the target pos. Returns false if no items in the group can cast.  
| _Source:_[[Command.scar
(708)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Boolean Cmd_CastAbilityPos( String sgroupname, String abilityname,
ScarPosition targetpos )  
---  
|  Checks the sgroup for an entity that can cast the ability and casts it on
the target pos. Returns false if no items in the group can cast.  
| _Source:_[[Command.scar
(691)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Boolean Cmd_CastAbilitySelf( String sgroupname, String abilityname )  
---  
|  Checks the sgroup for an entity that can cast the ability and casts on
itself Returns false if no items in the group can cast.  
| _Source:_[[Command.scar
(721)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Boolean Cmd_CastAbilitySGroup( String sgroupname, String abilityname, String
targetgroup )  
---  
|  Checks the sgroup for an entity that can cast the ability and casts it on
the target pos. Returns false if no items in the group can cast.  
| _Source:_[[Command.scar
(738)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Void Cmd_ConstructBlueprintMarker( String builderSGroup, String
buildingBlueprint, String markername )  
---  
|  Command an sgroup of builders to construct a building at a marker position  
| _Source:_[[Command.scar
(645)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Void Cmd_ConstructBlueprintOnEGroup( String builderSGroup, String
buildingBlueprint, String egroupName )  
---  
|  Command an sgroup of builders to construct a building an enity (for
listening posts etc)  
| _Source:_[[Command.scar
(654)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Void Cmd_ConstructBlueprintPos( String builderSGroup, String
buildingBlueprint, ScarPosition pos )  
---  
|  Command an sgroup of builders to construct a building at a position  
| _Source:_[[Command.scar
(627)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Void Cmd_EmptyBuilding( String buildinggroup )  
---  
|  Command all buildings in an EGroup to unload their squads  
| _Source:_[[Command.scar
(609)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Void Cmd_EmptyTransport( String sgroupname, ScarPosition pos )  
---  
|  Command all transports in an SGroup to move to position and unload  
| _Source:_[[Command.scar
(572)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Void Cmd_EnterBuilding( String sgroupname, String buildinggroup )  
---  
|  Command a SGroup to enter the first building in buildinggroup  
| _Source:_[[Command.scar
(590)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Void Cmd_EnterTransport( String sgroupname, String transportgroup )  
---  
|  Command a SGroup to enter a transport in transportgroup  
| _Source:_[[Command.scar
(553)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Void Cmd_Infiltrate( String sgroupName, Boolean on )  
---  
|  Enables/Disables infiltration for an sgroup  
| _Source:_[[Command.scar
(528)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Boolean Cmd_IsCapturing( String sgroupname, Boolean all )  
---  
|  Returns true if ALL or ANY squads in a group are currently capturing
something.  Set all to true to check for ALL or set to false to check for ANY  
| _Source:_[[Command.scar
(353)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Boolean Cmd_IsConstructingBuilding( String sgroupname, Boolean all )  
---  
|  Returns true if ALL or ANY squads in a group are currently constructing a
building.  Set all to true to check for ALL or set to false to check for ANY  
| _Source:_[[Command.scar
(367)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Boolean Cmd_IsProducingSquads( String egroupname, Boolean all )  
---  
|  Returns true if ALL or ANY entities in a group are currently producing
squads  Set all to true to check for ALL or set to false to check for ANY  
| _Source:_[[Command.scar
(381)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Boolean Cmd_IsReinforcing( String sgroupname, Boolean all )  
---  
|  Returns true if ALL or ANY squads in a group are currently calling for
reinforcments.  Set all to true to check for ALL or set to false to check for
ANY  
| _Source:_[[Command.scar
(312)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Boolean Cmd_IsReinforcingLeader( String sgroupname, Boolean all )  
---  
|  Returns true if ALL or ANY squads in a group are currently reinforcing a
leader.  Set all to true to check for ALL or set to false to check for ANY.  
| _Source:_[[Command.scar
(326)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Boolean Cmd_IsUpgrading( String sgroupname, Boolean all )  
---  
|  Returns true if ALL or ANY squads in a group are currently upgrading.  Set
all to true to check for ALL or set to false to check for ANY  
| _Source:_[[Command.scar
(338)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Void Cmd_JumpToMarker( String sgroupname, String markername )  
---  
|  Command an sgroup to jump to a given marker position.  Note: Jump
restrictions such as range etc apply.  
| _Source:_[[Command.scar
(477)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Void Cmd_JumpToPos( String sgroupname, Position position )  
---  
|  Command an sgroup to jump to a given position. The squad will jump to the
closest possible position.  Note: Jump restrictions such as range etc apply.  
| _Source:_[[Command.scar
(427)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
markerID Cmd_MoveToClosestMarker( String sgroupName, StringTable
markerNameTable )  
---  
|  Moves a squad group to the closest marker in a list of marker names.  
| _Source:_[[Command.scar
(485)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Void Cmd_MoveToEGroup( String sgroupname, String egroupname )  
---  
|  Move a squad group to the center of an entity group.  The move command will
be issued by the player owner of the first item in the group. This function
does nothing if the group is empty.  
| _Source:_[[Command.scar
(93)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Void Cmd_MoveToMarker( String sgroupname, String markername )  
---  
|  Move a squad group to a given markers position.  The move command will be
issued by the player owner of the first item in the group. This function does
nothing if the group is empty.  
| _Source:_[[Command.scar
(74)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Void Cmd_MoveToSGroup( String sourcesquadgroup, String targetsquadgroup )  
---  
|  Move a squad group to another squad group. This function should track the
target squad groups position.  The source squads will not stop moving until
they reach the targeted squad group.  
| _Source:_[[Command.scar
(113)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Void Cmd_Possesion( String sgroupName )  
---  
|  Calls possesion on a squads in a group. Requirments for possesion must be
met  
| _Source:_[[Command.scar
(755)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Void Cmd_RampageMarker( String sgroupname, String markername )  
---  
|  Order a squad group to ramapge to a marker pos/  
| _Source:_[[Command.scar
(790)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Void Cmd_RampagePos( String sgroupname, Position targetposition )  
---  
|  Order a squad group to ramapge to a position.  
| _Source:_[[Command.scar
(772)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Void Cmd_ReinforceLeader( String squadgroupname, Integer count )  
---  
|  Sends a reinforce leader command to all squads in a group. count represents
the number of commands to send.  Note: To create a squad bypassing the pre-
reqs and costs use Util_CreateSquadsAtPositionEx.  
| _Source:_[[Command.scar
(258)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Void Cmd_ReinforceTrooper( String squadgroupname, Integer count )  
---  
|  Sends a reinforce command to all squads in a group. count represents the
number of commands to send.  Note: To create a squad bypassing the pre-reqs
and costs use Util_CreateSquadsAtPositionEx.  
| _Source:_[[Command.scar
(283)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Void Cmd_SetMeleeStance( String squadgroupname, Integer stance )  
---  
|  Order a squad group set their stance. Use MSTANCE_Assault, MSTANCE_Ranged.
The order will be issued by the owner of the squad group. This function does
nothing if the squad group is empty.  
| _Source:_[[Command.scar
(239)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Void Cmd_SetStance( String squadgroupname, Integer stance )  
---  
|  Order a squad group set their stance. Use STANCE_Hold, STANCE_StandGround,
STANCE_Burn, STANCE_CeaseFire, or STANCE_Attack.  The order will be issued by
the owner of the squad group. This function does nothing if the squad group is
empty.  
| _Source:_[[Command.scar
(220)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Void Cmd_StopEntities( String egroupname )  
---  
|  Command an egroup to stop. This is the same as issuing a stop from the
taskbar  
| _Source:_[[Command.scar
(460)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Void Cmd_StopSquads( String sgroupname )  
---  
|  Command an sgroup to stop. This is the same as issuing a stop from the
taskbar  
| _Source:_[[Command.scar
(444)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Command.scar)  
  
Void Command_ConstructBuilding( PlayerID player, SGroupID builders, String
ebpname, Position pos )  
---  
|  Construct a building at a location  
| _Source:_[[LuaCommand.cpp
(365)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaCommand.cpp)  
  
Void Command_Entity( PlayerID player, EGroupID egroup, Integer entityCommand )  
---  
|  Send a entity command to a entity group(CMD_DefaultAction, CMD_Stop,
CMD_Destroy, CMD_BuildSquad, CMD_CancelProduction, CMD_RallyPoint)  Entity
commands are mostly used for buildings etc. If you need to issue commands to
units, use the Squad_Command function.  
| _Source:_[[LuaCommand.cpp
(239)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaCommand.cpp)  
  
Boolean Command_EntityAbilityPos( PlayerID player, EntityID caster, String
abilityName, Position pos )  
---  
|  Tries to have the entity cast the ability on a position.  Returns false if
the entity cannot cast the ability.  
| _Source:_[[LuaCommand.cpp
(582)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaCommand.cpp)  
  
Boolean Command_EntityAbilitySelf( PlayerID player, EntityID caster, String
abilityName )  
---  
|  Tries to have the entity cast the ability on itself.  Returns false if the
entity cannot do the ability.  
| _Source:_[[LuaCommand.cpp
(618)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaCommand.cpp)  
  
Void Command_EntityBuild( PlayerID player, EGroupID egroup, const char
*squad_blueprint_name )  
---  
|  Command the entity to build a certain squad blueprint.  Entity commands are
mostly used for buildings etc. Used when ordering to build something from a
building  
| _Source:_[[LuaCommand.cpp
(207)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaCommand.cpp)  
  
Void Command_EntityEntity( PlayerID player, EGroupID egroup, Integer
entityCommand, EGroupID target )  
---  
|  Send a entity-based command to an entity group.  Use this function to issue
orders that require a entity to an entity group (eg. order a building to
attack another building)  
See Command_Entity for a list of all the possible entityCommands.  
| _Source:_[[LuaCommand.cpp
(280)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaCommand.cpp)  
  
Void Command_EntityPos( PlayerID player, EGroupID egroup, Integer
entityCommand, Position target )  
---  
|  Send a position command to an entity group.  Use this function to issue
orders that require a position to an entity group (eg. set a rally point for a
building)  
See Command_Entity for a list of all the possible entityCommands.  
| _Source:_[[LuaCommand.cpp
(259)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaCommand.cpp)  
  
Void Command_EntityRelocate( PlayerID player, EntityID building, Position
position, Integer searchRadius )  
---  
|  Relocates a building to the closest free spot to 'position'.  A free spot
will be searched for only within 'searchRadius' meters of 'position'.  
| _Source:_[[LuaCommand.cpp
(320)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaCommand.cpp)  
  
Void Command_EntitySquad( PlayerID player, EGroupID egroup, Integer
entityCommand, SGroupID target )  
---  
|  Send a squad-based command to an entity group.  Use this function to issue
orders that require a squad to an entity group (eg. order a building to attack
a squad)  
See Command_Entity for a list of all the possible entityCommands.  
| _Source:_[[LuaCommand.cpp
(301)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaCommand.cpp)  
  
Boolean Command_HasBeenIssued( Integer cmd, Real secs )  
---  
|  Returns true if the given ssquad command has been issued in the last num of
seconds.  See Command_Entity for possible cmd types  
| _Source:_[[LuaCommand.cpp
(753)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaCommand.cpp)  
  
Boolean Command_HasBeenIssuedSquad( Integer squadCmd, Real secs )  
---  
|  Returns true if the given ssquad command has been issued in the last num of
seconds.  See Command_Squad for possible squadCmd types  
| _Source:_[[LuaCommand.cpp
(767)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaCommand.cpp)  
  
Void Command_Squad( PlayerID player, SGroupID sgroup, Integer squadCommand )  
---  
|  Send a squad command to a squad group  SCMD_DefaultAction, SCMD_Move,
SCMD_Stop, SCMD_Destroy, SCMD_BuildStructure, SCMD_Capture, SCMD_Attack,
SCMD_ReinforceTrooper, SCMD_ReinforceLeader, SCMD_UpgradeTrooper,
SCMD_CancelReinforcement, SCMD_AttackGround, SCMD_Melee, SCMD_Stance,
SCMD_StanceMelee, SCMD_AttackMove, SCMD_Jump, SCMD_Ability, SCMD_Attach,
SCMD_Detach, SCMD_Patrol, SCMD_ReinforceTrooperOverwatch,
SCMD_UpgradeTrooperOverwatch, SCMD_Repair, SCMD_Load, SCMD_Unload,
SCMD_Rampage, SCMD_UnloadHere, SCMD_DeployWeapon, SCMD_UndeployWeapon,
SCMD_HarvestOn, SCMD_HarvestOff, SCMD_HarvestSpawnSlotA,
SCMD_HarvestSpawnSlotB, SCMD_HarvestSpawnSlotC, SCMD_DirectSpawn,
SCMD_DirectSpawnRepeat, SCMD_DirectSpawnSetRally, SCMD_Cannibalize,
SCMD_BurrowToggle, SCMD_Entrench, SCMD_Uproot, SCMD_LightningFieldDischarge,
SCMD_MeleeDance The following have been removed. If they are needed let me
know (John Lydon) and I'll add them back making any changes that might be
needed given that the command is being invoked with no validation.
SCMD_HarvestSpawnSlotA SCMD_HarvestSpawnSlotB SCMD_HarvestSpawnSlotC
SCMD_DirectSpawn SCMD_DirectSpawnRepeat SCMD_DirectSpawnSetRally
SCMD_LightningFieldDischarge SCMD_MeleeDance  
| _Source:_[[LuaCommand.cpp
(107)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaCommand.cpp)  
  
Boolean Command_SquadAbilityPos( PlayerID player, SquadID caster, String
abilityname, Position pos )  
---  
|  Casts an ability at a location. Returns false if nothing can cast the
ability  
| _Source:_[[LuaCommand.cpp
(488)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaCommand.cpp)  
  
Boolean Command_SquadAbilitySelf( PlayerID player, SquadID caster, String
abilityname )  
---  
|  Tries to cast ability on self. Returns false if nothing can cast the
ability  
| _Source:_[[LuaCommand.cpp
(519)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaCommand.cpp)  
  
Boolean Command_SquadAbilitySGroup( PlayerID player, SquadID caster, String
abilityname, SGroupID target )  
---  
|  Tries to cast ability on a target sgroup. Returns false if nothing can cast
the ability  
| _Source:_[[LuaCommand.cpp
(549)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaCommand.cpp)  
  
Void Command_SquadEntity( PlayerID player, SGroupID sgroup, Integer
squadCommand, EGroupID target )  
---  
|  Send an entity command to a squad group.  Use this function to isssue an
entity-based command to a squad group. (eg. order a squad to attack a
building)  
See Command_Squad for a list of all the possible squadCommands  
| _Source:_[[LuaCommand.cpp
(141)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaCommand.cpp)  
  
Void Command_SquadExt( PlayerID player, SGroupID sgroup, Integer squadCommand,
Integer cmdparam, Integer cmdflags )  
---  
|  Send a squad command to a squad group with custom data  
| _Source:_[[LuaCommand.cpp
(62)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaCommand.cpp)  
  
Void Command_SquadPos( PlayerID player, SGroupID sgroup, Integer squadCommand,
Position target )  
---  
|  Send a position command to a squad group.  Use this function to issue
orders that require a position to a squad group (eg. order a squad to move to
position, or attack position)  
See Command_Squad for a list of all the possible squadCommands.  
| _Source:_[[LuaCommand.cpp
(116)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaCommand.cpp)  
  
Void Command_SquadSquad( PlayerID player, SGroupID sgroup, Integer
squadCommand, SGroupID target )  
---  
|  Send an squad-based command to a squad group.  Use this function to isssue
a squad-based command to a squad group. (eg. order a squad to attack another
squad)  
See Command_Squad for a list of all the possible squadCommands  
| _Source:_[[LuaCommand.cpp
(177)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaCommand.cpp)  
  
**Core**  
---  
**Functions**  
  
Void Event_Delay( Real seconds )  
---  
|  Pauses for a given amount of time. This function MUST be called from a CTRL
object in NISlet events only!  See Event_Start for more information on NISlet
events.  
| _Source:_[[Scar.cpp
(953)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/Scar/Scar.cpp)  
  
Boolean Event_IsAnyRunning( Void )  
---  
|  Returns true if any event is currently running  
| _Source:_[[Scar.cpp
(940)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/Scar/Scar.cpp)  
  
Boolean Event_IsRunning( LuaFunction f )  
---  
|  Returns true if a given event is running  
| _Source:_[[Scar.cpp
(946)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/Scar/Scar.cpp)  
  
Void Event_Skip( Void )  
---  
|  Completes execution of the event immediatley (all calls to Wait() are
ignored)  
| _Source:_[[Scar.cpp
(934)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/Scar/Scar.cpp)  
  
Void Event_Start( LuaFunction f, Integer priority )  
---  
|  Starts event. Event will not start until all rules are evaluated for this
frame!  The only time you should need this function is to start playing a
NISLet. If your NISLet is named NISLet01 you would call this function like so:  
  
Event_Start( NISLets.NISLet01, 0 )  
  
Events are run until a call to Wait() is hit. When the event reaches Wait() it
will not continue it execution until all controllers it is waiting for are
done.  
To add a controller to the block simply call the controller through the CTRL
object. For example, to call the Delay controller you should call
CTRL.Delay(5). This will make the succesive call to Wait delay for 5 seconds.  
  
Example: (NISLets are located in the .nis file for your mission)  
NISLets = {  
MyNISLet = function ( )  
  
print("Yo")  
CTRL.Event_Delay(3)  
print("This will show up right after Yo, it will not wait for 3 seconds")  
CTRL.Event_Delay(2)  
Event_Wait() -- execution will now delay for 5 seconds (waiting for
controllers)  
  
print("Yo, 5 seconds later")  
  
end  
  
To trigger the above NISLet from a Rule or your mission script you would call
Event_Start( NISLets.MyNISLet, 0 )  
  
If you start an event that has higher priority then the current event playing,
the current event will be cancelled.  
  
If you start an event that has lower or equal priority then the current event
playing, the event will be queued and it will play when the current event is
complete.  
  
Zero is the highest priority and Zero+N is lower priority.  
  
  
| _Source:_[[Scar.cpp
(925)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/Scar/Scar.cpp)  
  
Real Event_TimeSinceLast( Void )  
---  
|  Returns the time, in seconds, since the last NIS or Intel Event finished
playing  
| _Source:_[[Scar.cpp
(964)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/Scar/Scar.cpp)  
  
Void Rule_Add( LuaFunction f )  
---  
|  Add a rule to be executed every frame  
| _Source:_[[LuaRuleSystem.cpp
(523)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/Scar/LuaRuleSystem.cpp)  
  
Void Rule_AddDelay( LuaFunction f, Real delay )  
---  
|  Add a rule to be executed every frame, executed for the first time after
'delay' seconds  
| _Source:_[[LuaRuleSystem.cpp
(529)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/Scar/LuaRuleSystem.cpp)  
  
Void Rule_AddInterval( LuaFunction f, Real interval )  
---  
|  Add a rule to be executed at every 'interval' seconds  
| _Source:_[[LuaRuleSystem.cpp
(547)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/Scar/LuaRuleSystem.cpp)  
  
Void Rule_AddIntervalDelay( LuaFunction f, Real interval, Real delay )  
---  
|  Add a rule to be executed at every 'interval' seconds, executed for the
first time after 'delay' seconds  
| _Source:_[[LuaRuleSystem.cpp
(553)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/Scar/LuaRuleSystem.cpp)  
  
Void Rule_AddIntervalEx( LuaFunction f, Real interval, Integer calls )  
---  
|  Add a rule to be executed 'calls' times, at every 'interval' seconds  
| _Source:_[[LuaRuleSystem.cpp
(535)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/Scar/LuaRuleSystem.cpp)  
  
Void Rule_AddIntervalExDelay( LuaFunction f, Real interval, Integer calls,
Real delay )  
---  
|  Add a rule to be executed 'calls' times, at every 'interval' seconds,
executed for the first time after 'delay' seconds  
| _Source:_[[LuaRuleSystem.cpp
(541)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/Scar/LuaRuleSystem.cpp)  
  
Void Rule_AddOneShot( LuaFunction f, Real delay )  
---  
|  Add a rule to be executed once, after 'delay' seconds  
| _Source:_[[LuaRuleSystem.cpp
(559)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/Scar/LuaRuleSystem.cpp)  
  
Void Rule_Check_AddInterval( LuaFunction f, Real interval )  
---  
|  Checks to see if a Rule exists. If it does not exist, the rule will be
added to be executed at every 'interval' seconds  
| _Source:_[[WXPScarUtil.scar
(35)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
Void Rule_Check_AddIntervalEx( LuaFunction f, Real interval, Integer calls )  
---  
|  Checks to see if a Rule exists. If it does not exist, the rule will be
added to be executed 'calls' times, at every 'interval' seconds  
| _Source:_[[WXPScarUtil.scar
(23)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
Void Rule_Check_AddOneShot( LuaFunction f, Real interval )  
---  
|  Checks to see if a Rule exists. If it does not exist, the rule will be
added to be executed once, after 'interval' seconds  
| _Source:_[[WXPScarUtil.scar
(47)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
Void Rule_Check_Remove( LuaFunction f )  
---  
|  Checks to see if a Rule exists. If it does, it will be deleted. If it
doesn't there will be no result.  
| _Source:_[[WXPScarUtil.scar
(59)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
Boolean Rule_Exists( LuaFunction f )  
---  
|  Test if a rule is currently active  
| _Source:_[[LuaRuleSystem.cpp
(438)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/Scar/LuaRuleSystem.cpp)  
  
Void Rule_Remove( LuaFunction f )  
---  
|  Remove a currently active rule  
| _Source:_[[LuaRuleSystem.cpp
(506)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/Scar/LuaRuleSystem.cpp)  
  
Void Rule_RemoveAll( Void )  
---  
|  Kills all rules.  
| _Source:_[[LuaRuleSystem.cpp
(447)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/Scar/LuaRuleSystem.cpp)  
  
Void Rule_RemoveAllExcept( LuaConfig::RefTable exceptions )  
---  
|  Removes all rules other than the listed exceptions.  
| _Source:_[[LuaRuleSystem.cpp
(458)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/Scar/LuaRuleSystem.cpp)  
  
Void Scar_AddInit( LuaFunction f )  
---  
|  Register an init function with the scar system.  This init function will be
called when scar is started up.  
**Important: Make sure you do not register two functions with the same name;
the init function names should be unique.  
| _Source:_[[Scar.cpp
(791)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/Scar/Scar.cpp)  
  
Void Scar_AddLoad( LuaFunction function )  
---  
|  Register a load function with the scar system.  This load function will be
called when scar is started up while loading a savegame.  
**Important: Make sure you do not register two functions with the same name;
the load function names should be unique.  
| _Source:_[[Scar.cpp
(851)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/Scar/Scar.cpp)  
  
Boolean Scar_InitExists( LuaFunction f )  
---  
|  Returns true if an init function exists  
| _Source:_[[Scar.cpp
(839)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/Scar/Scar.cpp)  
  
Boolean Scar_LoadExists( LuaFunction function )  
---  
|  Returns true if a load function exists  
| _Source:_[[Scar.cpp
(897)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/Scar/Scar.cpp)  
  
Void Scar_RemoveInit( LuaFunction f )  
---  
|  Unregister an init function that was registered from Scar_AddInit  
| _Source:_[[Scar.cpp
(827)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/Scar/Scar.cpp)  
  
Void Scar_RemoveLoad( LuaFunction function )  
---  
|  Unregister a load function that was registered from Scar_AddLoad  
| _Source:_[[Scar.cpp
(885)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/Scar/Scar.cpp)  
  
**CpuInterface**  
---  
**Functions**  
  
Void Cpu_AssignWaypoint( PlayerID player, MarkerID marker, Real preference )  
---  
|  Assigns a cpu player to a marker to gather forces with a priority  The
preference works in an additive way. Thus, if the preferences are:  
Marker1: 10  
Marker2: 20  
Marker3: 5  
Then the probability that the next unit built gathers at marker3 is
5/(10+20+5) = ~14% chance  
  
| _Source:_[[LuaCpuInterface.cpp
(452)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/CpuPlayer/LuaCpuInterface.cpp)  
  
Void Cpu_ClearBuildingLimits( PlayerID player )  
---  
|  Removes all the building limits set by Cpu_SetBuildingLimit  The
building_name corresponds to the file name  
(e.g. "space_marine_vehicle_building" and not "machine_cult")  
| _Source:_[[LuaCpuInterface.cpp
(433)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/CpuPlayer/LuaCpuInterface.cpp)  
  
Void Cpu_CounterVictoryObj( PlayerID player )  
---  
|  Gets the AI to try to take back the closest VO  
| _Source:_[[LuaCpuInterface.cpp
(523)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/CpuPlayer/LuaCpuInterface.cpp)  
  
Void Cpu_DoString( PlayerID player, String s )  
---  
|  Run this string in the AI of player  
| _Source:_[[LuaCpuInterface.cpp
(384)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/CpuPlayer/LuaCpuInterface.cpp)  
  
Void Cpu_Enable( PlayerID player, Boolean enable )  
---  
|  Enables/Disables a cpuplayer  
| _Source:_[[LuaCpuInterface.cpp
(143)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/CpuPlayer/LuaCpuInterface.cpp)  
  
Void Cpu_EnableAll( Boolean enable )  
---  
|  Enables/Disables all cpuplayers  
| _Source:_[[LuaCpuInterface.cpp
(166)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/CpuPlayer/LuaCpuInterface.cpp)  
  
Void Cpu_EnableComponent( PlayerID player, Boolean enable, Integer ct )  
---  
|  Enables/disables a component of the AI  Components:  
CT_Attacking  
CT_Defending  
CT_Resourcing  
CT_BuildUnits  
CT_BuildBuildings  
CT_BuildResearch  
CT_BuildAddOns  
CT_Tactics  
| _Source:_[[LuaCpuInterface.cpp
(342)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/CpuPlayer/LuaCpuInterface.cpp)  
  
Void Cpu_ForceAttack( PlayerID player, PlayerID attack )  
---  
|  Force the AI to attack  
| _Source:_[[LuaCpuInterface.cpp
(489)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/CpuPlayer/LuaCpuInterface.cpp)  
  
Integer Cpu_GetDifficulty( PlayerID player )  
---  
|  Get the AI difficulty setting of this player  AD_Easy  
AD_Standard  
AD_Hard  
AD_Advanced  
AD_Insane  
  
| _Source:_[[LuaCpuInterface.cpp
(546)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/CpuPlayer/LuaCpuInterface.cpp)  
  
Boolean Cpu_IsCpuPlayer( PlayerID player )  
---  
|  Returns true if player is a cpu player  
| _Source:_[[LuaCpuInterface.cpp
(396)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/CpuPlayer/LuaCpuInterface.cpp)  
  
Boolean Cpu_IsDebugging( PlayerID player )  
---  
|  Returns true if we are currently debugging player  
| _Source:_[[LuaCpuInterface.cpp
(402)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/CpuPlayer/LuaCpuInterface.cpp)  
  
Boolean Cpu_IsEnabled( PlayerID player )  
---  
|  Returns true if player is a CpuPlayer and is enabled  
| _Source:_[[LuaCpuInterface.cpp
(156)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/CpuPlayer/LuaCpuInterface.cpp)  
  
Void Cpu_LockEGroup( PlayerID cpu_player, EGroup egroup )  
---  
|  Lock an EGroup from the cpuplayer  NOTE: Only use this for strategic points
and buildings! It won't work for anything else  
| _Source:_[[CpuPlayerUtil.scar
(69)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/CpuPlayerUtil.scar)  
  
Void Cpu_LockEGroupAcrossPlayers( EGroup egroup )  
---  
|  Lock an EGroup from all cpuplayers  NOTE: Only use this for strategic
points and buildings! It won't work for anything else  
| _Source:_[[CpuPlayerUtil.scar
(107)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/CpuPlayerUtil.scar)  
  
Void Cpu_LockEntity( PlayerID player, Integer id )  
---  
|  Lock an entity so the cpuplayer can't touch it  Lockable entities:
buildings and strategic points. If you would like to lock a squad, use
Cpu_LockSquad  
| _Source:_[[LuaCpuInterface.cpp
(279)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/CpuPlayer/LuaCpuInterface.cpp)  
  
Void Cpu_LockSGroup( PlayerID cpu_player, SGroup sgroup )  
---  
|  Lock an SGroup from the cpuplayer  
| _Source:_[[CpuPlayerUtil.scar
(49)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/CpuPlayerUtil.scar)  
  
Void Cpu_LockSGroupAcrossPlayers( SGroup sgroup )  
---  
|  Lock an SGroup from all cpuplayers  
| _Source:_[[CpuPlayerUtil.scar
(82)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/CpuPlayerUtil.scar)  
  
Void Cpu_LockSquad( PlayerID player, Integer id )  
---  
|  Lock a squad so the cpuplayer can't touch it  Locking a squad forces the
cpuplayer to let go of control of the squad so designers can do what they like
with them without fear of the AI conflicting  
| _Source:_[[LuaCpuInterface.cpp
(271)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/CpuPlayer/LuaCpuInterface.cpp)  
  
Void Cpu_ResetBuildTable( PlayerID player )  
---  
|  Reset the demand table  
| _Source:_[[LuaCpuInterface.cpp
(186)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/CpuPlayer/LuaCpuInterface.cpp)  
  
Void Cpu_ResetClassPreferences( PlayerID player )  
---  
|  Reset the preferences for unit classes  
| _Source:_[[LuaCpuInterface.cpp
(228)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/CpuPlayer/LuaCpuInterface.cpp)  
  
Void Cpu_SetBuildDemand( PlayerID player, String name, Real start, Real
increment )  
---  
|  Set an entry in the demand table (Use SetBuildTable instead of this
function)  
| _Source:_[[LuaCpuInterface.cpp
(180)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/CpuPlayer/LuaCpuInterface.cpp)  
  
Void Cpu_SetBuildingLimit( PlayerID player, String building_name, Integer
limit )  
---  
|  Puts a limit on the number of this type of building that can be built  The
building_name corresponds to the file name  
(e.g. "space_marine_vehicle_building" and not "machine_cult")  
| _Source:_[[LuaCpuInterface.cpp
(417)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/CpuPlayer/LuaCpuInterface.cpp)  
  
Void Cpu_SetBuildingLimitsTable( PlayerID cpu_player, Table buildings_table )  
---  
|  Set limits to the buildings that an AI can build  An example buildings
table:  
local buildings_table =  
{  
{"space_marine_vehicle_building", 2},  
{"space_marine_listening_post", 1}  
}  
The first argument is the building name, the second is the number of those
buildings the AI can build  
| _Source:_[[CpuPlayerUtil.scar
(40)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/CpuPlayerUtil.scar)  
  
Void Cpu_SetBuildTable( PlayerID cpu_player, Table build_table )  
---  
|  Set a build order table for the cpu_player  An example build table:  
local build_table =  
{  
{"space_marine_squad_servitor", 1, 5},  
{"space_marine_squad_scout", 2, 3}  
}  
The first number in each entry is the starting value -- the lowest number gets
built first  
The second number is the increment that happens each time the unit is built  
NOTE: Setting build demand table clobbers the class preferences  
| _Source:_[[CpuPlayerUtil.scar
(21)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/CpuPlayerUtil.scar)  
  
Void Cpu_SetClassPreference( PlayerID player, Integer unit_class, Real
preference )  
---  
|  Set the preference for a particular unit class  UnitClasses:  
UC_LightInfantryLow  
UC_LightInfantryMed  
UC_LightInfantryHigh  
UC_HeavyInfantryMed  
UC_HeavyInfantryHigh  
UC_VehicleLow  
UC_VehicleMed  
UC_VehicleHigh  
UC_MonsterMed  
UC_MonsterHigh  
UC_Commander  
UC_BuildingLow  
UC_BuildingMed  
UC_BuildingHigh  
  
The preference works in an additive way. Thus, if the preferences are:  
UC_LightInfantry: 10  
UC_HeavyInfantry: 20  
UC_Vehicle: 5  
Then the probability that a vehicle is built next is 5/(10+20+5) = ~14% chance  
NOTE: Setting class preferences clobbers the build demand table  
| _Source:_[[LuaCpuInterface.cpp
(222)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/CpuPlayer/LuaCpuInterface.cpp)  
  
Void Cpu_SetDifficultyForDummies( PlayerID cpu_player, Integer
difficulty_setting )  
---  
|  Set the difficulty without worrying if the Cpu is enabled or not  If you
set the difficulty on a Cpu that's disabled, it'll crash. This should take
care of that. NOTE: You can always use the regular one, this is only if you
don't know or may not know  
| _Source:_[[CpuPlayerUtil.scar
(214)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/CpuPlayerUtil.scar)  
  
Void Cpu_SetLippy( PlayerID player, Boolean enable )  
---  
|  If enabled, cpu player talks smack  
| _Source:_[[LuaCpuInterface.cpp
(471)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/CpuPlayer/LuaCpuInterface.cpp)  
  
Void Cpu_SetMaxPercentage( PlayerID player, Real percent )  
---  
|  Set the AI to have a maximum army of a percentage of the enemy army
[0.0,1.0]  
| _Source:_[[LuaCpuInterface.cpp
(560)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/CpuPlayer/LuaCpuInterface.cpp)  
  
Void Cpu_UnlockAll( PlayerID player )  
---  
|  Unlock all locked resources so the cpuplayer has control of them  
| _Source:_[[LuaCpuInterface.cpp
(318)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/CpuPlayer/LuaCpuInterface.cpp)  
  
Void Cpu_UnlockEGroup( PlayerID cpu_player, EGroup egroup )  
---  
|  Unlock an EGroup from the cpuplayer  NOTE: Only use this for strategic
points and buildings! It won't work for anything else  
| _Source:_[[CpuPlayerUtil.scar
(150)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/CpuPlayerUtil.scar)  
  
Void Cpu_UnlockEGroupAcrossPlayers( EGroup egroup )  
---  
|  Lock an EGroup from all cpuplayers  NOTE: Only use this for strategic
points and buildings! It won't work for anything else  
| _Source:_[[CpuPlayerUtil.scar
(189)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/CpuPlayerUtil.scar)  
  
Void Cpu_UnlockEntity( PlayerID player, Integer id )  
---  
|  Unlock an entity so the cpuplayer has control of it  
| _Source:_[[LuaCpuInterface.cpp
(301)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/CpuPlayer/LuaCpuInterface.cpp)  
  
Void Cpu_UnlockSGroup( PlayerID cpu_player, SGroup sgroup )  
---  
|  Unlock an SGroup from the cpuplayer  
| _Source:_[[CpuPlayerUtil.scar
(130)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/CpuPlayerUtil.scar)  
  
Void Cpu_UnlockSGroupAcrossPlayers( SGroup sgroup )  
---  
|  Lock an SGroup from all cpuplayers  
| _Source:_[[CpuPlayerUtil.scar
(163)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/CpuPlayerUtil.scar)  
  
Void Cpu_UnlockSquad( PlayerID player, Integer id )  
---  
|  Unlock a squad so the cpuplayer has control of it  
| _Source:_[[LuaCpuInterface.cpp
(287)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/CpuPlayer/LuaCpuInterface.cpp)  
  
**Entity**  
---  
**Functions**  
  
Void EGroup_Add( EGroupID group, EntityID entity )  
---  
|  Adds an entity to the end of a group if the group doesnt already have it.  
| _Source:_[[LuaGroup.cpp
(162)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Void EGroup_AddGroup( EGroupID group, EGroupID grouptoadd )  
---  
|  Appends the entities in one group to another group.  All entities from
'grouptoadd' will be added to 'group'.  
If 'group' already contains an entity from 'grouptoadd' it will not be added.  
This function does not clear the contents of 'grouptoadd'.  
Example: Add group2 (0, 10, 11, 22) to group1 (1, 11, 20) --> group1 would now
be (1, 11, 20, 0, 10, 22)  
  
| _Source:_[[LuaGroup.cpp
(132)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Boolean EGroup_CanSeeEGroup( String egroupname, String targetegroupname,
Boolean all )  
---  
|  Returns true if ALL or ANY entities in a group can see ALL or ANY entities
in a given egroup.  
| _Source:_[[Groups.scar
(301)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Boolean EGroup_CanSeeSGroup( String egroupname, String targetsgroupname,
Boolean all )  
---  
|  Returns true if ALL or ANY entities in a group can see ALL or ANY squads in
a given sgroup.  
| _Source:_[[Groups.scar
(316)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Boolean EGroup_CheckActiveCommand( String groupname, Integer cmd, Boolean all
)  
---  
|  Returns true if ALL or ANY items in a group have the given active command
See Entity_GetActiveCommand for valid command types  
| _Source:_[[Groups.scar
(541)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Void EGroup_Clear( EGroupID egroup )  
---  
|  Removes all entities from a group  
| _Source:_[[LuaGroup.cpp
(121)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Boolean EGroup_Compare( EGroupID group1, EGroupID group2 )  
---  
|  Returns true if the contents of the two groups are equal. Order of the
entities does not matter.  
| _Source:_[[LuaGroup.cpp
(156)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Boolean EGroup_ContainsAddOn( String groupname, String addonname, Boolean all
)  
---  
|  Returns true if ALL or ANY items in a group have built the given addon  
| _Source:_[[Groups.scar
(571)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Boolean EGroup_ContainsBlueprints( EGroupID egroup, LuaConfig::RefTable
blueprintTable, Boolean all )  
---  
|  Check if a group contains ALL or ANY of the items in a blueprint table.
See SGroup_ContainsBlueprints for more info.  
| _Source:_[[LuaGroup.cpp
(45)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaGroup.cpp)  
  
Boolean EGroup_ContainsEntity( EGroupID egroup, EntityID entity )  
---  
|  Returns true if an sgroup contains a given squad  
| _Source:_[[LuaGroup.cpp
(349)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Integer EGroup_Count( EGroupID egroup )  
---  
|  Returns the total number of spawned and despawned entities in a group.  
| _Source:_[[LuaGroup.cpp
(103)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Integer EGroup_CountDeSpawned( EGroupID egroup )  
---  
|  Returns the number of despawned entities in a group.  
| _Source:_[[LuaGroup.cpp
(115)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Integer EGroup_CountSpawned( EGroupID egroup )  
---  
|  Returns the number of spawned entities in a group.  
| _Source:_[[LuaGroup.cpp
(109)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
EGroupID EGroup_Create( String name )  
---  
|  Returns a new entity group with the given name.  Entity groups are used for
buildings and objects such as rocks and trees.  
If you need to issue orders to a group vehicles or units you must use a
SquadGroup.  
| _Source:_[[LuaGroup.cpp
(62)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Void EGroup_CreateFromEGroup( String newGroupName, String fromGroupName,
String blueprint )  
---  
|  Creates an egroup (if one doesn't exist) and adds to it entities that have
a specified blueprint that are part of a different group.  If the group being
created already exists, it will be appended to. Entities will not be removed
from the from group.  
| _Source:_[[LuaGroup.cpp
(171)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaGroup.cpp)  
  
EGroupID EGroup_CreateIfNotFound( String name )  
---  
|  Find a entity group from name. Creates a new one with given name if it
doesnt exist.  
| _Source:_[[Groups.scar
(331)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Void EGroup_DeSpawn( String groupname )  
---  
|  Despawn all spawned entities in a group.  
| _Source:_[[Groups.scar
(479)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Void EGroup_Destroy( EGroupID egroup )  
---  
|  Manually destroy a group that you dont need anymore.  
| _Source:_[[LuaGroup.cpp
(82)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Void EGroup_DestroyAllEntities( String groupname )  
---  
|  Destroys all spawned and despawned entities in a group.  Be careful not to
confuse this with EGroup_Destroy which destroys the group and NOT the items it
contains. This function will destroy spawned and despawned items in a group  
| _Source:_[[Groups.scar
(425)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Boolean EGroup_Exists( String name )  
---  
|  Returns true if the entity group with the given name exists  
| _Source:_[[LuaGroup.cpp
(229)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Boolean EGroup_ForceAddOn( String groupname, String addonname )  
---  
|  Gives addon to all members of the group  
| _Source:_[[Groups.scar
(587)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Boolean EGroup_ForEach( EGroupID egroup, LuaBinding::StackVarFunction f )  
---  
|  Call a lua function for each item in a group. Function will recieve
(groupid, itemindex, itemid) and should return true to break or false to
continue.  function Rule_Test( )  
local DespawnEntity = function( egroupid, itemindex, entityID )  
Entity_Despawn( entityID )  
end  
  
EGroup_ForEach( EGroup_FromName("eg_PlayersHQ"), DespawnEntity )  
end  
Note: This function iterates over SPAWNED ENTITIES ONLY.  
| _Source:_[[LuaGroup.cpp
(343)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Boolean EGroup_ForEachAllOrAny( EGroupID egroup, Boolean all,
LuaBinding::StackVarFunction f )  
---  
|  Call a lua function for each item in a group. Function will recieve
(groupid, itemindex, itemid) and should return a bool.  This is used for
checking if ALL or ANY items in a group match a given predicate. (eg. Are all
items in a group choas marines)  
Note: This function iterates over SPAWNED ENTITIES ONLY.  
| _Source:_[[LuaGroup.cpp
(329)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Boolean EGroup_ForEachAllOrAnyEx( EGroupID egroup, Boolean all,
LuaBinding::StackVarFunction f, Boolean spawned, Boolean despawned )  
---  
|  Same as EGroup_ForEachAllOrAny except you have a choice to iterate over
spawned entities, despawned entities, or both.  
| _Source:_[[LuaGroup.cpp
(243)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Boolean EGroup_ForEachEx( EGroupID egroup, LuaBinding::StackVarFunction f,
Boolean spawned, Boolean despawned )  
---  
|  Same as EGroup_ForEach except you have a choice to iterate over spawned
entities, despawned entities, or both.  
| _Source:_[[LuaGroup.cpp
(287)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Boolean EGroup_ForEachExPosition( EGroupID egroup,
LuaBinding::StackVarFunction f, Position position, Boolean spawned, Boolean
despawned )  
---  
|  Same as EGroup_ForEach except you have a choice to iterate over spawned
entities, despawned entities, or both and passes the position to the scar
function.  
| _Source:_[[LuaGroup.cpp
(131)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaGroup.cpp)  
  
EGroupID EGroup_FromName( String name )  
---  
|  Find an entity group with a given name.  
| _Source:_[[LuaGroup.cpp
(88)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Real EGroup_GetAvgHealth( String groupname )  
---  
|  Returns the average health of all units in a entity group as a weighted
percent [0.0, 1.0].  Example: A group of entities with health 20/100 and
100/1000 would return 120/1100 ( approx 11 % )  
| _Source:_[[Groups.scar
(370)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
EntityID EGroup_GetDeSpawnedEntityAt( EGroupID group, Integer index )  
---  
|  Returns the despawned entity at the given index.  Use
EGroup_GetSpawnedEntityAt if you want the spawned items in the group  
Use index 1 to get the first entity in the group.  
It is an error if index > EGroup_GetCountDeSpawned()  
  
| _Source:_[[LuaGroup.cpp
(197)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Boolean EGroup_GetHealthInvulnerable( String groupname, Boolean all )  
---  
|  Check invulnerablity state for ALL or ANY entity in an entity group.  Set
all param to true to check for ALL or set to false to check for ANY.  
| _Source:_[[Groups.scar
(453)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
String EGroup_GetName( EGroupID egroup )  
---  
|  Returns the name of a given entity group.  
| _Source:_[[LuaGroup.cpp
(237)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Position EGroup_GetPosition( EGroupID group )  
---  
|  Returns the center position of an entity group.  
| _Source:_[[LuaGroup.cpp
(213)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
EntityID EGroup_GetSpawnedEntityAt( EGroupID group, Integer index )  
---  
|  Returns the spawned entity at the given index.  Use
EGroup_GetDeSpawnedEntityAt if you want the despawned items in the group  
Use index 1 to get the first entity in the group.  
It is an error if index > EGroup_GetCountSpawned()  
  
| _Source:_[[LuaGroup.cpp
(178)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Real EGroup_GetTotalHealthCurrent( String groupName )  
---  
|  Returns the sum of the current healths of all entities in the group.  
| _Source:_[[WXPGroups.scar
(39)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPGroups.scar)  
  
Real EGroup_GetTotalHealthMax( String groupName )  
---  
|  Returns the sum of the maximum healths of all entities in the group.  
| _Source:_[[WXPGroups.scar
(56)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPGroups.scar)  
  
Boolean EGroup_HasStrategicPointWithStructure( String groupname )  
---  
|  Return true if any entities in a group contain a strategic point with a
structure on it  
| _Source:_[[Groups.scar
(521)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Void EGroup_Intersection( EGroupID group, EGroupID grouptointersect )  
---  
|  Performs a group intersection.  Only entities that are in both groups will
be added to 'group'.  
The contents of 'grouptointersect' will not be changed.  
Example: group = (1,2,3,4,5,6) grouptointersect = (2,4,6,8,10) --> group will
now equal (2,4,6)  
| _Source:_[[LuaGroup.cpp
(150)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Boolean EGroup_IsCapturedByPlayer( String groupname, PlayerID playerId,
Boolean all )  
---  
|  Returns true if all or any strategic points in a group have been captured.
This function will ignore all entities that cannot be captured and will return
false if no entities in the group can be captured.  
| _Source:_[[Groups.scar
(346)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Boolean EGroup_IsEmpty( String name )  
---  
|  Returns true if a named entity group contains no spawned or despawned
entities  
| _Source:_[[Groups.scar
(338)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Boolean EGroup_IsInCover( String egroupname, Boolean all )  
---  
|  Returns true if ALL or ANY entities are in cover.  
| _Source:_[[Groups.scar
(266)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Boolean EGroup_IsRelocating( String groupName, Boolean all )  
---  
|  Returns whether all or any entities in the group are relocating  If 'all'
is true, all entities must be relocating for the function to return true. If
'all' is false, at least one entity must be relocating.  
| _Source:_[[WXPGroups.scar
(27)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPGroups.scar)  
  
Boolean EGroup_IsSelected( String groupname )  
---  
|  Return true if all items in a group are selected  
| _Source:_[[Groups.scar
(511)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Boolean EGroup_IsShrouded( String groupName, Boolean all )  
---  
|  Returns whether all or any entities in the group are shrouded  If 'all' is
true, all entities must be shrouded for the function to return true. If 'all'
is false, at least one entity must be shrouded.  
| _Source:_[[WXPScarUtil.scar
(327)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
Boolean EGroup_IsUnderAttack( String egroupname, Boolean all )  
---  
|  Returns true if ALL or ANY entities are under attack.  
| _Source:_[[Groups.scar
(290)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Boolean EGroup_IsUnderAttackByPlayer( String egroupname, Boolean all, PlayerID
player )  
---  
|  Returns true if ALL or ANY entities are under attack.  
| _Source:_[[Groups.scar
(277)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Void EGroup_Remove( EGroupID group, EntityID entity )  
---  
|  Removes an entity from a group.  
| _Source:_[[LuaGroup.cpp
(168)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Void EGroup_RemoveGroup( EGroupID group, EGroup *groupToRemove )  
---  
|  Removes the entities in one group from another group.  If 'group' does not
contain an entity from 'groupToRemove', that entity will be skipped.  
Example: Remove group2 (0, 10, 11, 22) from group1 (0, 10, 11, 12, 13, 14) -->
group1 would now be (12, 13, 14)  
| _Source:_[[LuaGroup.cpp
(140)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Void EGroup_ResetConstructionState( String groupname )  
---  
|  Call Entity_ResetConstructionState for all spawned buildings  See
Entity_ResetConstructionState for more info  
| _Source:_[[Groups.scar
(558)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Void EGroup_ResetPlayerOwner( String groupname )  
---  
|  Resets the player owner to the world for all entities in the group  
| _Source:_[[Groups.scar
(409)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Void EGroup_ReSpawn( String groupname )  
---  
|  Respawn all despawned entities in a group.  
| _Source:_[[Groups.scar
(468)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Void EGroup_ReSpawnMarker( String!groupname!String markerName )  
---  
|  Respawns all entities in a group at a given position  
| _Source:_[[Groups.scar
(504)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Void EGroup_ReSpawnPosition( String!groupname!ScarPosition position )  
---  
|  Respawns all entities in a group at a given position  
| _Source:_[[Groups.scar
(490)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Void EGroup_SelfDestroy( String egroupname, Boolean spawnedOnly )  
---  
|  Takes the given egroupname and issues the 'Destroy' command to all
entities. It should behave the same as if the player hit the delete key for
each member.  To absolutely kill entities, this should be used instead of
either EGroup_SetAvgHealth(egroupname, 0) or
EGroup_DestroyAllEntities(egroupname) as both of these do not always
accomplish the desired effect  
| _Source:_[[WXPScarUtil.scar
(264)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
Real EGroup_SetAvgHealth( String groupname, Real healthPercent )  
---  
|  Sets the health of each unit in an entity group to a given percent [0.0,
1.0].  
| _Source:_[[Groups.scar
(383)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Void EGroup_SetConstructionComplete( String groupname )  
---  
|  Forces all buildings in progress to complete their construction state  
| _Source:_[[Groups.scar
(600)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Void EGroup_SetHealthInvulnerable( String groupname, Boolean enabled )  
---  
|  Enable/Disable invulnerablity for an entire entity group.  IMPORTANT: You
must disable invulnerability for everytime you enable it!  
| _Source:_[[Groups.scar
(438)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Void EGroup_SetPlayerOwner( String groupname, PlayerID owner )  
---  
|  Changes the player owner for all spawned and despawned entities of an
EGroup.  
| _Source:_[[Groups.scar
(396)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Void EGroup_Shroud( String groupName, Boolean enable )  
---  
|  Enables or disables the shroud ability for all entities in the group that
have the ability  Shroud will be turned on if 'enable' is true and turned off
when it is false  
| _Source:_[[WXPScarUtil.scar
(290)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
Void EGroup_Uncapture( String groupName )  
---  
|  Uncaptures any captured strategic point or relic in the group  
| _Source:_[[WXPGroups.scar
(73)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPGroups.scar)  
  
Boolean Entity_CanSeeEntity( EntityID entity, EntityID target )  
---  
|  Returns true if a target entity is in the entities sight radius and is NOT
infiltrated  
| _Source:_[[LuaEntity.cpp
(303)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaEntity.cpp)  
  
Boolean Entity_CanSeeSquad( EntityID entity, SquadID target )  
---  
|  Returns true if a target squad is in the squads sight radius and is NOT
infiltrated.  
| _Source:_[[LuaEntity.cpp
(321)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaEntity.cpp)  
  
Boolean Entity_ContainsAddOn( EntityID entity, String addonname )  
---  
|  Returns true if addon has been built for the given entity  
| _Source:_[[LuaEntity.cpp
(484)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaEntity.cpp)  
  
EntityID Entity_Create( String blueprint, PlayerID player, Position pos )  
---  
|  Creates an entity at a given position and assigns it to a given player.
'blueprint' is a string value containing the name of the entity blueprint.  
| _Source:_[[LuaEntity.cpp
(37)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaEntity.cpp)  
  
Boolean Entity_CreateBuildingMarker( PlayerID player, String egroupName,
String blueprint, String markerName, Real constructionPercent )  
---  
|  Creates a building for the specified player at the given marker at some
percentage into construction  When placing the building, this function will
ignore placement failures due to the control radius, FOW blocking or ground
cover blocking. The function returns true if it manages to create the building
and false otherwise (logs error on failure).  
| _Source:_[[LuaEntity.cpp
(667)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaEntity.cpp)  
  
Boolean Entity_CreateBuildingPosition( PlayerID player, String egroupName,
String blueprint, Position position, Real constructionPercent )  
---  
|  Creates a building for the specified player at the given position at some
percentage into construction  When placing the building, this function will
ignore placement failures due to the control radius, FOW blocking or ground
cover blocking. The function returns true if it manages to create the building
and false otherwise (logs error on failure).  
| _Source:_[[LuaEntity.cpp
(560)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaEntity.cpp)  
  
Void Entity_DeSpawn( EntityID entity )  
---  
|  DeSpawn the entity at its current position  
| _Source:_[[LuaEntity.cpp
(134)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaEntity.cpp)  
  
Void Entity_Destroy( EntityID entity )  
---  
|  Remove an entity from the world and destroy it.  
| _Source:_[[LuaEntity.cpp
(68)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaEntity.cpp)  
  
Void Entity_ForceAddOn( EntityID building, String addonname )  
---  
|  Instantly builds an addon on a building, ignoring building requirments.  
| _Source:_[[LuaEntity.cpp
(528)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaEntity.cpp)  
  
EntityID Entity_FromWorldID( Integer id )  
---  
|  Get an entity from a mission editor ID.  
| _Source:_[[LuaEntity.cpp
(75)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaEntity.cpp)  
  
Integer Entity_GetActiveCommand( EntityID entity )  
---  
|  Returns the active entity command. Some valid entity commands:
STATEID_Attack, STATEID_StructureBuilding, STATEID_StrategicPointCapture,
STATEID_Dead, STATEID_GetBackUp, STATEID_Idle, STATEID_Pause,
STATEID_DeployWeapon  
| _Source:_[[LuaEntity.cpp
(150)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaEntity.cpp)  
  
Integer Entity_GetBlueprintID( EntityID entity )  
---  
|  Returns the ID of the entity blueprint  
| _Source:_[[LuaEntity.cpp
(169)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaEntity.cpp)  
  
Integer Entity_GetBlueprintIDFromName( String blueprint )  
---  
|  Returns the ID of the blueprint from blueprint file name  
| _Source:_[[LuaEntity.cpp
(175)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaEntity.cpp)  
  
String Entity_GetBlueprintName( EntityID entity )  
---  
|  Returns the name of the entity blueprint (from the attribute editor)  
| _Source:_[[LuaEntity.cpp
(163)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaEntity.cpp)  
  
Real Entity_GetBuildingProgress( EntityID entity )  
---  
|  Returns the construction progress (with range [0.0, 1.0] for a given
entity. Returns 0.0 if the entity is not a building.  
| _Source:_[[LuaEntity.cpp
(367)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaEntity.cpp)  
  
Integer Entity_GetCoverType( EntityID entity )  
---  
|  Returns the type of cover an entity is in.  Returns CT_None if entity does
not have cover extension Returns one of the possible cover types: CT_None,
CT_Light, CT_Heavy, CT_Negative, CT_Blocking, CT_Stealth  
| _Source:_[[LuaEntity.cpp
(255)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaEntity.cpp)  
  
Integer Entity_GetGameID( EntityID entity )  
---  
|  Returns the entities unique id in the world  
| _Source:_[[LuaEntity.cpp
(191)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaEntity.cpp)  
  
Real Entity_GetHealth( EntityID entity )  
---  
|  Returns the health of an entity.  Health will be zero for entities with no
health extension.  
| _Source:_[[LuaEntity.cpp
(73)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaEntity.cpp)  
  
Boolean Entity_GetHealthInvulnerable( EntityID entity )  
---  
|  Returns true if an entity is invulnerable.  
| _Source:_[[LuaEntity.cpp
(420)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaEntity.cpp)  
  
Real Entity_GetHealthMax( EntityID entity )  
---  
|  Returns the max health of an entity.  Max health will be zero for entities
with no health extension.  
| _Source:_[[LuaEntity.cpp
(87)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaEntity.cpp)  
  
PlayerID Entity_GetPlayerOwner( EntityID entity )  
---  
|  Returns the Player owner of the given entity. Entity MUST NOT be owned by
the world.  
| _Source:_[[LuaEntity.cpp
(147)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaEntity.cpp)  
  
Position Entity_GetPosition( EntityID entity )  
---  
|  Returns the position of the entity. The position is currently a lua table
with three entries (x, y, z)  
| _Source:_[[LuaEntity.cpp
(90)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaEntity.cpp)  
  
String Entity_GetProductionQueueItemName( EntityID entity, Integer index )  
---  
|  Returns the name of the production item with index in range of [0,n-1]
There are currently 3 types of production items. PQ_Squads, PQ_AddOns, and
PQ_Research. Any of these items can in a production queue.  
  
The results of this function will vary depending on the production items type.
For PQ_Squads, the squad blueprint name will be returned, for PQ_AddOns the
AddOn name will be returned, and for PQ_Research the research name will be
returned.  
  
Use Entity_GetProductionQueueItemType to get the type of a given production
queue item if you are interested in such things.  
| _Source:_[[LuaEntity.cpp
(206)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaEntity.cpp)  
  
Integer Entity_GetProductionQueueItemType( EntityID entity, Integer index )  
---  
|  Returns the production type (PQ_AddOn, PQ_Squad or PQ_Research) for a
production queue item with index.  
| _Source:_[[LuaEntity.cpp
(179)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaEntity.cpp)  
  
Integer Entity_GetProductionQueueSize( EntityID entity )  
---  
|  Returns the number of items in the entities production queue.  It is an
error to call this function on an entity that does not have a production
queue.  
Use Entity_HasProductionQueue to check that the entity has a queue.  
| _Source:_[[LuaEntity.cpp
(159)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaEntity.cpp)  
  
Boolean Entity_GetWorldOwner( EntityID entity )  
---  
|  Returns true if the entity is owned by the world  
| _Source:_[[LuaEntity.cpp
(197)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaEntity.cpp)  
  
Boolean Entity_HasProductionQueue( EntityID entity )  
---  
|  Returns true if an entity has a production queue.  
| _Source:_[[LuaEntity.cpp
(171)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaEntity.cpp)  
  
Boolean Entity_IsAbilityActive( EntityID entity, String abilityName )  
---  
|  Returns whether the specified ability is active for the entity.  
| _Source:_[[LuaEntity.cpp
(273)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaEntity.cpp)  
  
Boolean Entity_IsBuilding( EntityID e )  
---  
|  Returns true if the given entity is a constructable building  
| _Source:_[[LuaEntity.cpp
(432)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaEntity.cpp)  
  
Boolean Entity_IsCapturedByPlayer( EntityID entity, PlayerID player )  
---  
|  Returns true if a strategic point (an entity) is 100% captured by a given
player.  Check that the entity is a strategic point using Entity_IsStrategic
point before calling this function.  
| _Source:_[[LuaEntity.cpp
(347)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaEntity.cpp)  
  
Boolean Entity_IsInCover( EntityID entityId )  
---  
|  Returns true if entity is in cover.  
| _Source:_[[Entity.scar
(10)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Entity.scar)  
  
Boolean Entity_IsRelocating( EntityID entity )  
---  
|  
| _Source:_[[LuaEntity.cpp
(287)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaEntity.cpp)  
  
Boolean Entity_IsStrategicPoint( EntityID entity )  
---  
|  Returns true if an entity is a strategic point (eg. it can be captured)  
| _Source:_[[LuaEntity.cpp
(339)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaEntity.cpp)  
  
Boolean Entity_IsUnderAttack( EntityID entity )  
---  
|  Returns true if the entity was attacked in the last second.  
| _Source:_[[LuaEntity.cpp
(297)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaEntity.cpp)  
  
Boolean Entity_IsUnderAttackByPlayer( EntityID entity, PlayerID player )  
---  
|  Returns true if the entity was attacked by the given player over the last
second.  
| _Source:_[[LuaEntity.cpp
(267)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaEntity.cpp)  
  
Void Entity_ResetConstructionState( EntityID e )  
---  
|  Resets the construction state for a given building. You will not be able to
build stuff from the building until construction is completed  
| _Source:_[[LuaEntity.cpp
(454)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaEntity.cpp)  
  
Void Entity_ScatterFromSquad( EntityID entity, Real fMaxRadius )  
---  
|  Offsets entity from squad middle (specified distance is max)  
| _Source:_[[LuaEntity.cpp
(504)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaEntity.cpp)  
  
Void Entity_SetBuildingProgress( EntityID entity, Real progress )  
---  
|  Sets the construction progress for the entity.  After this function is
called, the entity will be in the construction state. The construction
progress needs to be in the [0.0, 1.0] range. This function will fail if the
entity is not a building.  
| _Source:_[[LuaEntity.cpp
(377)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaEntity.cpp)  
  
Void Entity_SetConstructionComplete( EntityID e )  
---  
|  Forces a building in progress to complete construction  
| _Source:_[[LuaEntity.cpp
(468)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaEntity.cpp)  
  
Void Entity_SetHealth( EntityID entity, Real healthPercent )  
---  
|  Set the health of an entity. healthPercent must be in the range [0.0, 1.0].  
| _Source:_[[LuaEntity.cpp
(134)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaEntity.cpp)  
  
Void Entity_SetHealthInvulnerable( EntityID entity, Boolean enabled )  
---  
|  Make an entity invulnerable to physical damage.  IMPORTANT: You must
disable invulnerability for everytime you enable it!  
| _Source:_[[LuaEntity.cpp
(400)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaEntity.cpp)  
  
Void Entity_SetPlayerOwner( EntityID entity, PlayerID owner )  
---  
|  Changes the owner of the given squad.  
| _Source:_[[LuaEntity.cpp
(100)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaEntity.cpp)  
  
Void Entity_SetPosition( EntityID entity, Position pos )  
---  
|  Sets the position of the entity. The position is currently a lua table with
three entries (x, y, z)  
| _Source:_[[LuaEntity.cpp
(96)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaEntity.cpp)  
  
Void Entity_SetWorldOwner( EntityID entity )  
---  
|  Sets the owner of the entity to the world  
| _Source:_[[LuaEntity.cpp
(203)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaEntity.cpp)  
  
Void Entity_Spawn( EntityID entity )  
---  
|  Spawn the entity at its current position  
| _Source:_[[LuaEntity.cpp
(122)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaEntity.cpp)  
  
Boolean Entity_StrategicPointHasStructure( EntityID e )  
---  
|  Returns true the given strategic point has a structure on it  Throws an
error if entity is not a strategic point  
| _Source:_[[LuaEntity.cpp
(440)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaEntity.cpp)  
  
**FOW**  
---  
**Functions**  
  
Void FOW_Reset( Void )  
---  
|  Resets the revealed FOW areas and destroys all ghosted structures.  
| _Source:_[[LuaFOW.cpp
(328)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaFOW.cpp)  
  
Void FOW_RevealAll( Void )  
---  
|  Reveal FOW for all players  
| _Source:_[[LuaFOW.cpp
(266)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaFOW.cpp)  
  
Void FOW_RevealArea( Real x, Real z, Real radius, Real durationSecs )  
---  
|  Reveals a circular area for all alive players over a given duration. YOU
SHOULD ONLY CALL THIS ONCE FOR EACH AREA.  Pass in a duration of -1 for
indefinite duration ( until unreveal is called )  
| _Source:_[[LuaFOW.cpp
(116)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaFOW.cpp)  
  
Void FOW_RevealEGroup( EGroupID group, Real durationSecs )  
---  
|  Reveals an entity groups line of sight(LOS) for all alive players over a
given duration. YOU SHOULD ONLY CALL THIS ONCE FOR EACH AREA.  Pass in a
duration of -1 for indefinite duration ( until the entities are dead )  
| _Source:_[[LuaFOW.cpp
(183)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaFOW.cpp)  
  
Void FOW_RevealEntity( EntityID entity, Real durationSecs )  
---  
|  Reveals an entities line of sight (LOS) for all alive players over a given
duration. YOU SHOULD ONLY CALL THIS ONCE FOR EACH AREA.  Pass in a duration of
-1 for indefinite duration ( until the entity is dead )  
| _Source:_[[LuaFOW.cpp
(149)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaFOW.cpp)  
  
Void FOW_RevealMarker( String markername, Real durationSecs )  
---  
|  Reveals an area the size of a given markers proximity at that markers
position for a given amount of time. YOU SHOULD ONLY CALL THIS ONCE FOR EACH
AREA.  This function will reveal the FOW for ALL alive players.  
| _Source:_[[ScarUtil.scar
(428)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
Void FOW_RevealSGroup( SGroupID group, Real durationSecs )  
---  
|  Reveals a squad groups line of sight(LOS) for all alive players over a
given duration. YOU SHOULD ONLY CALL THIS ONCE FOR EACH AREA.  Pass in a
duration of -1 for indefinite duration ( until the squads are dead )  
| _Source:_[[LuaFOW.cpp
(205)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaFOW.cpp)  
  
Void FOW_RevealSquad( SquadID squad, Real durationSecs )  
---  
|  Reveals a squads line if sight(LOS) for all alive players over a given
duration. YOU SHOULD ONLY CALL THIS ONCE FOR EACH AREA.  Pass in a duration of
-1 for indefinite duration ( until the entity is dead )  
| _Source:_[[LuaFOW.cpp
(166)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaFOW.cpp)  
  
Void FOW_TagEGroup( PlayerID player, EGroupID group )  
---  
|  Adds all items in a group to a given players FOW.  Items line of sight will
be visible until it is destroyed or UnTag is called.  
| _Source:_[[LuaFOW.cpp
(252)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaFOW.cpp)  
  
Void FOW_TagSGroup( PlayerID player, SGroupID group )  
---  
|  Adds all items in a group to a given players FOW.  Items line of sight will
be visible until it is destroyed or UnTag is called.  
| _Source:_[[LuaFOW.cpp
(227)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaFOW.cpp)  
  
Void FOW_UnRevealAll( Void )  
---  
|  Use to undo a FOW_RevealAll  
| _Source:_[[LuaFOW.cpp
(296)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaFOW.cpp)  
  
Void FOW_UnRevealArea( Real x, Real z, Real radius )  
---  
|  UnReveals a circular area for all alive players. YOU SHOULD ONLY CALL THIS
ONCE FOR EACH AREA.  
| _Source:_[[LuaFOW.cpp
(132)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaFOW.cpp)  
  
Void FOW_UnRevealMarker( String markername )  
---  
|  Unreveals an area the size of a given markers proximity at that markers
position. YOU SHOULD ONLY CALL THIS IF YOU HAVE USED FOW_RevealMarker ON THAT
MARKER PREVIOUSLY.  This function will unreveal the FOW for ALL alive players.  
| _Source:_[[WXPScarUtil.scar
(452)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
Void FOW_UnTagEGroup( PlayerID player, EGroupID group )  
---  
|  Removes items from a players FOW that were added using FOW_TagEGroup  
| _Source:_[[LuaFOW.cpp
(259)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaFOW.cpp)  
  
Void FOW_UnTagSGroup( PlayerID player, SGroupID group )  
---  
|  Removes items from a players FOW that were added using FOW_TagSGroup  
| _Source:_[[LuaFOW.cpp
(239)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaFOW.cpp)  
  
**Game**  
---  
**Functions**  
  
Void Misc_ForceAutoSwitchTeamColor( PlayerID pPlayer, Boolean enabled )  
---  
|  Forces teamcolor of a entity to switch colors when assigned to the
indicated player  Second parameter set the auto team color switch to be
enabled for this player.. By default teamcolors do not switch when an entity
changes players Misc_ForceAutoSwitchTeamColor(playerID, enable )  
| _Source:_[[LuaGameMisc.cpp
(187)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaGameMisc.cpp)  
  
Integer Misc_GetLocalPlayerID( Void )  
---  
|  Returns the player ID of the local player. Returns -1 if no local player.
You can never assume that there will be a local player! There is no local
player in recorded games and ai vs ai games.  
| _Source:_[[LuaGameMisc.cpp
(40)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaGameMisc.cpp)  
  
Void Misc_PlayerTeamColor( PlayerID pPlayer, const char *filename )  
---  
|  Forces a player teamcolor to the specified set.  Second parameter
corresponds to team specific id i.e. if real filename is ork_team1.rtx this
parameter is team1. Default multiplayer colors are default_1 ..
Misc_PlayerTeamColor(playerID, "filenameid")  
| _Source:_[[LuaGameMisc.cpp
(170)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaGameMisc.cpp)  
  
Void Player_DoNotPrecache( PlayerID pPlayer, LuaConfig::RefTable ebps )  
---  
|  Do not pre-cache the specified player's EBPs in single player missions
This function will validate all blueprint names.  
For example, you can turn off pre-caching for g_Player1 (assuming this player
is setup) by:  
g_Player1NoPrecacheTable =  
{  
"chaos_greater_sacrificial_circle"  
"chaos_thermo_plasma_generator"  
"chaos_raptor"  
"chaos_raptor_aspiring_champion"  
"chaos_bloodthirster"  
"chaos_rhino"  
"chaos_obliterator"  
"chaos_daemon_prince"  
}  
  
Player_DoNotPrecache( g_Player1, g_Player1NoPrecacheTable )  
| _Source:_[[LuaGameMisc.cpp
(132)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaGameMisc.cpp)  
  
String PlayerProfile_GetVar( String varName )  
---  
|  Retrieve a custom value in current player profile. Returns an empty string
if value does not exist  
| _Source:_[[LuaGameMisc.cpp
(99)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaGameMisc.cpp)  
  
Void PlayerProfile_SetVar( String varName, String val )  
---  
|  Save a custom value in current player profile.  
| _Source:_[[LuaGameMisc.cpp
(81)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaGameMisc.cpp)  
  
Integer Tut_GetLocalPlayerIndex( Void )  
---  
|  Returns the local player index to be used with World_GetPlayerAt.  
| _Source:_[[LuaGameMisc.cpp
(56)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaGameMisc.cpp)  
  
**Localization**  
---  
**Functions**  
  
LocString Loc_ConvertNumber( Integer number )  
---  
|  
| _Source:_[[LuaLocalizer.cpp
(65)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaLocalizer.cpp)  
  
LocString Loc_FormatText1( Integer formatID, LocString arg1 )  
---  
|  
| _Source:_[[LuaLocalizer.cpp
(34)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaLocalizer.cpp)  
  
LocString Loc_FormatText2( Integer formatID, LocString arg1, LocString arg2 )  
---  
|  
| _Source:_[[LuaLocalizer.cpp
(42)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaLocalizer.cpp)  
  
LocString Loc_FormatText3( Integer formatID, LocString arg1, LocString arg2,
LocString arg3 )  
---  
|  
| _Source:_[[LuaLocalizer.cpp
(50)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaLocalizer.cpp)  
  
LocString Loc_FormatText4( Integer formatID, LocString arg1, LocString arg2,
LocString arg3, LocString arg4 )  
---  
|  
| _Source:_[[LuaLocalizer.cpp
(58)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaLocalizer.cpp)  
  
LocString Loc_FormatTime( Integer formatID, Integer secs )  
---  
|  
| _Source:_[[LuaLocalizer.cpp
(80)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaLocalizer.cpp)  
  
**Marker**  
---  
**Functions**  
  
Boolean Marker_DoesNumberAttributeExist( MarkerID marker, String attrname )  
---  
|  Returns true if a generic number attribute exists for the marker type.  
| _Source:_[[LuaMarker.cpp
(151)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaMarker.cpp)  
  
Boolean Marker_DoesStringAttributeExist( MarkerID marker, String attrname )  
---  
|  Returns true if a generic string attribute exists for the marker type.  
| _Source:_[[LuaMarker.cpp
(140)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaMarker.cpp)  
  
Boolean Marker_Exists( String name, String type )  
---  
|  Returns true if marker exists.  
| _Source:_[[LuaMarker.cpp
(79)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaMarker.cpp)  
  
MarkerID Marker_FromName( String name, String type )  
---  
|  Returns a ScarMarker given its name and type from the Mission Editor.  The
type is defined in the markers list of the mission editor when placing
markers.  
You will need the result of this function to call any functions that start
with Marker_  
| _Source:_[[LuaMarker.cpp
(64)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaMarker.cpp)  
  
String Marker_GetName( MarkerID marker )  
---  
|  Returns the name of a given marker. This value gets set in the Mission
Editor.  
| _Source:_[[LuaMarker.cpp
(99)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaMarker.cpp)  
  
Real Marker_GetNumberAttribute( MarkerID marker, String attrname )  
---  
|  Returns a generic number attribute defined in a marker.  Different marker
types have different attributes. Note: All marker types have Name and
Proximity. Do not use this function to retrieve these values, use
Marker_GetName and Marker_GetProximity instead.  
| _Source:_[[LuaMarker.cpp
(113)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaMarker.cpp)  
  
Position Marker_GetPosition( MarkerID marker )  
---  
|  Returns the position of a given marker.  
| _Source:_[[LuaMarker.cpp
(87)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaMarker.cpp)  
  
Real Marker_GetProximity( MarkerID marker )  
---  
|  Returns the proximity of a given marker. This value gets set in the Mission
Editor.  
| _Source:_[[LuaMarker.cpp
(93)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaMarker.cpp)  
  
String Marker_GetStringAttribute( MarkerID marker, String attrname )  
---  
|  Returns a generic string attribute defined in a marker.  Different marker
types can have different attributes.  
Note: All marker types have Name and Proximity. Do not use this function to
retrieve these values, use Marker_GetName and Marker_GetProximity instead.  
See markertypes.lua for a listing of all the marker types.  
| _Source:_[[LuaMarker.cpp
(129)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaMarker.cpp)
_References:_[[MarkerTypes.lua]](references/\($ROOT\)\\Engine\\Data\\MEData\\MarkerTypes.lua)  
  
String Marker_GetType( MarkerID marker )  
---  
|  Returns the typename of a given marker. This is the typename from the
Mission Editor (name displayed when placing markers)  
| _Source:_[[LuaMarker.cpp
(105)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaMarker.cpp)  
  
Boolean Marker_InProximity( MarkerID marker, Position pos )  
---  
|  Returns true if the given position is in the markers proximity radius.  
| _Source:_[[LuaMarker.cpp
(162)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaMarker.cpp)  
  
**MetaMap**  
---  
**Functions**  
  
Integer MetaMap_GetAttackerRaceIndex( Void )  
---  
|  Returns the race index for attacker in the current game.  This function
will throw an exception if called outside of a Meta Map game.  
| _Source:_[[LuaMetaMap.cpp
(91)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaMetaMap.cpp)  
  
String MetaMap_GetAttackerRaceName( Void )  
---  
|  Returns the race name for the attacker in the current game.  This function
will throw an exception if called outside of a Meta Map game.  
| _Source:_[[LuaMetaMap.cpp
(64)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaMetaMap.cpp)  
  
Integer MetaMap_GetAttackingRaceStartingEntitiesCount( Void )  
---  
|  Returns the number of starting entities a race will currently be allocated.
Race starting entities are given through the Forward Base mechanism  
This function will throw an exception if called outside of a Meta Map game or
an unknown race is specified.  
| _Source:_[[LuaMetaMap.cpp
(307)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaMetaMap.cpp)  
  
Void MetaMap_GetAttackingRaceStartingEntitiesList( LuaTable
startingEntityNameList )  
---  
|  Returns a list of starting entities a race will currently be allocated.
This function will throw an exception if called outside of a Meta Map game, an
unknown race is specified or an out of range index is given.  
| _Source:_[[WXPMetaMap.scar
(31)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPMetaMap.scar)  
  
String MetaMap_GetAttackingRaceStartingEntity( Integer index )  
---  
|  Returns the indexed starting entity for the attacking race.  Use the
function MetaMap_GetRaceStartingEntitiesCount to determine the number of
starting squads a race will be allocated.  
This function will throw an exception if called outside of a Meta Map game, an
unknown race is specified or an out of range index is given.  
| _Source:_[[LuaMetaMap.cpp
(326)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaMetaMap.cpp)  
  
Integer MetaMap_GetAttackingTerritoryIndex( Void )  
---  
|  Returns the territory index for the attacker in the current game.  This
function will throw an exception if called outside of a Meta Map game.  
| _Source:_[[LuaMetaMap.cpp
(156)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaMetaMap.cpp)  
  
Integer MetaMap_GetDefenderRaceIndex( Void )  
---  
|  Returns the race index for the defender in the current game.  This function
will throw an exception if called outside of a Meta Map game.  
| _Source:_[[LuaMetaMap.cpp
(128)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaMetaMap.cpp)  
  
String MetaMap_GetDefenderRaceName( Void )  
---  
|  Returns the race name for the defender in the current game.  This function
will throw an exception if called outside of a Meta Map game.  
| _Source:_[[LuaMetaMap.cpp
(112)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaMetaMap.cpp)  
  
Integer MetaMap_GetDefendingTerritoryIndex( Void )  
---  
|  Returns the territory index for the defender in the current game.  This
function will throw an exception if called outside of a Meta Map game.  
| _Source:_[[LuaMetaMap.cpp
(170)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaMetaMap.cpp)  
  
Integer MetaMap_GetPlayerRaceIndex( Void )  
---  
|  Returns the index of the meta map player's race.  This function will throw
an exception if called outside of a Meta Map game.  
| _Source:_[[LuaMetaMap.cpp
(50)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaMetaMap.cpp)  
  
String MetaMap_GetPlayerRaceName( Void )  
---  
|  Returns the name of the meta map player's race.  This function will throw
an exception if called outside of a Meta Map game.  
| _Source:_[[LuaMetaMap.cpp
(34)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaMetaMap.cpp)  
  
String MetaMap_GetRaceStartingSquadName( String raceName, Integer index )  
---  
|  Returns the indexed starting squad for a race.  Use the function
MetaMap_GetRaceStartingSquadsCount to determine the number of starting squads
a race will be allocated.  
This function will throw an exception if called outside of a Meta Map game, an
unknown race is specified or an out of range index is given.  
| _Source:_[[LuaMetaMap.cpp
(265)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaMetaMap.cpp)  
  
Integer MetaMap_GetRaceStartingSquadsCount( String raceName )  
---  
|  Returns the number of starting squads a race will currently be allocated.
Race starting squads are given through several possible mechanisms, including
the owned territories for the race (and thus changes as a race gains or loses
territories).  
This function will throw an exception if called outside of a Meta Map game or
an unknown race is specified.  
| _Source:_[[LuaMetaMap.cpp
(228)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaMetaMap.cpp)  
  
Void MetaMap_GetRaceStartingSquadsList( String raceName, LuaTable
startingSquadNameList )  
---  
|  Returns a list of starting squads a race will currently be allocated.  This
function will throw an exception if called outside of a Meta Map game, an
unknown race is specified or an out of range index is given.  
| _Source:_[[WXPMetaMap.scar
(11)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPMetaMap.scar)  
  
Integer MetaMap_GetTerritoryMilitaryStrength( Integer _territoryIndex )  
---  
|  Returns the military strength of the given territory.  This function will
throw an exception if called outside of a Meta Map game.  
| _Source:_[[LuaMetaMap.cpp
(198)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaMetaMap.cpp)  
  
Integer MetaMap_GetTerritoryOpponentCount( Integer territoryIndex )  
---  
|  Returns the number of AI opponents in the given territory.  This function
will throw an exception if called outside of a Meta Map game.  
| _Source:_[[LuaMetaMap.cpp
(397)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaMetaMap.cpp)  
  
Integer MetaMap_GetTerritoryOpponentDifficulty( Integer territoryIndex,
Integer opponentIndex )  
---  
|  Returns the difficulty of a given opponent in a given territory.  Opponent
indices are 0 based. The return value will be one of: AD_Easy, AD_Standard,
AD_Hard, AD_Advanced or AD_Insane.  
This function will throw an exception if called outside of a Meta Map game.  
| _Source:_[[LuaMetaMap.cpp
(425)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaMetaMap.cpp)  
  
Integer MetaMap_GetTerritoryOwnerRaceIndex( Integer _territoryIndex )  
---  
|  Returns the race index for the owner of the given territory.  This function
will throw an exception if called outside of a Meta Map game.  
| _Source:_[[LuaMetaMap.cpp
(184)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaMetaMap.cpp)  
  
Boolean MetaMap_IsAttackingTerritoryIndexValid( Void )  
---  
|  Returns true if there is a valid attacking territory index, false if not.
This function will throw an exception if called outside of a Meta Map game.  
| _Source:_[[LuaMetaMap.cpp
(142)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaMetaMap.cpp)  
  
Boolean MetaMap_IsTerritoryStronghold( Integer _territoryIndex )  
---  
|  Returns true if the given territory is currently a stronghold, false
otherwise.  This function will throw an exception if called outside of a Meta
Map game.  
| _Source:_[[LuaMetaMap.cpp
(212)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaMetaMap.cpp)  
  
Void MetaMap_UpdatePlayerWargear( SigmaPlayer *player )  
---  
|  Updates the wargear research for the given player.  This function will
throw an exception if called outside of a Meta Map game.  
| _Source:_[[LuaMetaMap.cpp
(359)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaMetaMap.cpp)  
  
**Path**  
---  
**Functions**  
  
Void CPath_Blendout( Real blendOut )  
---  
|  Blends out of the current camera path with the supplied blendOut duration
(in seconds).  In order to call this, you must have called CPath_Start() or
one of the CPath_Cut functions  
  
This function can be called through a CTRL and waited on.  
| _Source:_[[LuaNISletAnim.cpp
(739)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaNISletAnim.cpp)  
  
Void CPath_CutToPath( String cpath, String fromkeyframe, String tokeyframe )  
---  
|  Cuts to a new section of a started path, OR to a section of a different
path.  This function can be called through a CTRL and waited on.  
| _Source:_[[LuaNISletAnim.cpp
(603)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaNISletAnim.cpp)  
  
Void CPath_CutToPoint( String cpath, String keyframe )  
---  
|  Instantly cut to a point on a path.  Since this function is instant, it
makes no sense to call it through a CTRL  
| _Source:_[[LuaNISletAnim.cpp
(679)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaNISletAnim.cpp)  
  
Boolean CPath_IsPlaying( Void )  
---  
|  Returns true if a camera is playing OR waiting to be blended out  
| _Source:_[[LuaNISletAnim.cpp
(729)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaNISletAnim.cpp)  
  
Void  CPath_PresetCamera( String canimName, String startKey, String endKey )  
---  
|  Positions the camera view at the start of the first path so the game can
fade up to a 'ready' shot. MUST be used first before any other CPath's are
started. Should use CPath_CutToPath() to follow up.  
| _Source:_[[WXPScarUtil.scar
(162)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
Void CPath_Start( String cpath, String fromkeyframe, String tokeyframe )  
---  
|  Starts a camera path immediately.  Only one camera path can be started at a
time. Once a camera path is started, it is ok to cut to a different path or to
play sections from the same path.  
  
Once the frame specified by tokeyframe has been reached, the camera will pause
and hold on that position until you cut to another section or it blends out
using the blendout value.  
  
The keyframe strings represent the names of the keyframes as specified in the
ME.  
  
This function can be called through a CTRL and waited on.  
| _Source:_[[LuaNISletAnim.cpp
(570)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaNISletAnim.cpp)  
  
Void EPath_Finish( String eanimname )  
---  
|  Removes the attached entity from the path  
| _Source:_[[LuaNISletAnim.cpp
(937)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaNISletAnim.cpp)  
  
Void EPath_Start( String eanimname, String fromkeyframe, String tokeyframe,
EGroupID egroup )  
---  
|  Moves/Rotates an entity group along a path. Entity remains at end of path
until EPath_Finish is called.  Works the same as SPath_Start  
| _Source:_[[LuaNISletAnim.cpp
(931)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaNISletAnim.cpp)  
  
Void EPath_StartEx( String eanimname, String fromkeyframe, String tokeyframe,
EGroupID egroup, Real speed, Boolean autoFinish )  
---  
|  Moves/Rotates an entity group along a path.  Works the same as
SPath_StartEx  
| _Source:_[[LuaNISletAnim.cpp
(890)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaNISletAnim.cpp)  
  
Boolean Fade_IsFading( Void )  
---  
|  Returns true if a fade is currently playing.  
| _Source:_[[LuaNISletAnim.cpp
(972)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaNISletAnim.cpp)  
  
Void Fade_Start( Real timeSecs, Boolean in )  
---  
|  Starts a black screen fade. Set in to true to fade in and set to false to
fade out.  This function can be called through a CTRL object and waited on.
Will not fade out if the screen is already faded.  
| _Source:_[[LuaNISletAnim.cpp
(1040)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaNISletAnim.cpp)  
  
Void Fade_StartColor( Real timeSecs, ScarColor color, Boolean in )  
---  
|  Starts a color screen fade. Screen will fade to passed in color. Set in to
true to fade in and set to false to fade out.  This function can be called
through a CTRL object and waited on. Will not fade out if the screen is
already faded.  
| _Source:_[[LuaNISletAnim.cpp
(987)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaNISletAnim.cpp)  
  
Void Path_KeyframeWait( String pathname, String keyframe )  
---  
|  Wait for a path to reach a certain keyframe. Can be used on any type of
path anim.  
| _Source:_[[LuaNISletAnim.cpp
(959)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaNISletAnim.cpp)  
  
Void SGroup_WaitForCount( SGroupID sgroup, Integer count, Integer countType )  
---  
|  Call through a CTRL and use a wait to wait until a squad is a certain size.
Use countType: CT_Equal, CT_LessThanEqual, CT_GreaterThanEqual. Note: Function
must be called through a CTRL.  
| _Source:_[[LuaNISletAnim.cpp
(1047)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaNISletAnim.cpp)  
  
Void SPath_Finish( String sanimname )  
---  
|  Removes the attached squads from the path and puts them back into
pathfinding.  
| _Source:_[[LuaNISletAnim.cpp
(848)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaNISletAnim.cpp)  
  
Void SPath_Start( String sanimname, String fromkeyframe, String tokeyframe,
SGroupID sgroup )  
---  
|  Moves a squad along a path.  The squad will move along the terrain
regardless of the height of the path. The squad will also be removed from
pathfinding while traversing the path.  
  
This function can be called through a CTRL object and waited on.  
| _Source:_[[LuaNISletAnim.cpp
(842)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaNISletAnim.cpp)  
  
Void SPath_StartEx( String sanimname, String fromkeyframe, String tokeyframe,
SGroupID sgroup, Real speed, Boolean autoFinish )  
---  
|  Starts a squad path with a speed override.  This function works just like
SPath_Start. The speed override use this speed for all points. Set speed to
zero to use default.  
  
Setting autoFinsih to true will automagically call SPath_Finish at the end of
the path.  
| _Source:_[[LuaNISletAnim.cpp
(799)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaNISletAnim.cpp)  
  
**Player**  
---  
**Functions**  
  
EGroup *Player_GetEntities( PlayerID player )  
---  
|  Returns an EntityGroup containing all the players entities.  This function
returns a 'global' entity group with the name '__Player%dEntities', where %d
is the player ID. This means that you should never need to destroy it./n
However, if you do destroy it, it will be recreated the next time this
function is called.  
| _Source:_[[LuaPlayer.cpp
(568)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
SGroup *Player_GetSquads( PlayerID player )  
---  
|  Returns a SquadGroup containing all the players units.  This function
returns a 'global' squad group with the name '__Player%dSquads', where %d is
the player ID. This means that you should never need to destroy it./n However,
if you do destroy it, it will be recreated the next time this function is
called.  
| _Source:_[[LuaPlayer.cpp
(559)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Void Player_AddResource( PlayerID playerId, Integer resourceType, Real value )  
---  
|  Add resource to player, as opposed to just setting it.  
| _Source:_[[Player.scar
(235)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Player.scar)  
  
SGroupID Player_AddSquadsToSGroup( PlayerID playerId, String squadgroupName )  
---  
|  For the given player, get all of the squads gathered into a squadgroup of
your naming.  Squads will be added to given squad group. If the given squad
group does not exist it will be created.  
| _Source:_[[Player.scar
(246)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Player.scar)  
  
Boolean Player_AreSquadsNearMarker( PlayerID playerID, String markername )  
---  
|  Returns true if ANY of a players squads are in proximity of a marker  
| _Source:_[[Player.scar
(469)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Player.scar)  
  
Boolean Player_CanSeeEGroup( PlayerID playerId, String egroupname, Boolean all
)  
---  
|  Returns true if a player can see ALL or ANY items in an egroup  
| _Source:_[[Player.scar
(284)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Player.scar)  
  
Boolean Player_CanSeeEntity( PlayerID player, EntityID entity )  
---  
|  Returns true if a player can see a given entity  
| _Source:_[[LuaPlayer.cpp
(706)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Boolean Player_CanSeePosition( PlayerID player, Position pos )  
---  
|  Returns true if a player can see a given position.  
| _Source:_[[LuaPlayer.cpp
(720)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Boolean Player_CanSeeSGroup( PlayerID playerId, String sgroupname, Boolean all
)  
---  
|  Returns true if a player can see ALL or ANY items in an sgroup  
| _Source:_[[Player.scar
(300)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Player.scar)  
  
Boolean Player_CanSeeSquad( PlayerID player, SquadID squad, Boolean all )  
---  
|  Returns true if a player can see ALL or ANY troopers in a given squad  Set
all to true to check that ALL troopers are visible or set to false to check
for ANY.  
| _Source:_[[LuaPlayer.cpp
(713)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Void Player_DespawnAll( PlayerID pPlayer, Boolean bDespawnBuildings, Boolean
bDespawnSquads )  
---  
|  DeSpawn a players buildings and/or squads depending on the booleans you
pass in  
| _Source:_[[LuaPlayer.cpp
(463)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Void Player_DestroyAll( PlayerID pPlayer, Boolean bDestroyBuildings, Boolean
bDestroySquads, Boolean bDisownSPs )  
---  
|  Destroy a players buildings, squads and disown their SPs depending on the
booleans you pass in  
| _Source:_[[LuaPlayer.cpp
(386)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
PlayerID Player_FromId( Integer id )  
---  
|  Returns a player given a player id from the ME. NOTE: this is a temp
function, and will be replaced with Player_FromName  
| _Source:_[[LuaPlayer.cpp
(261)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
PlayerID Player_FromName( String name )  
---  
|  Get a player using their name from the Mission Editor. NOT DONE YET  
| _Source:_[[LuaPlayer.cpp
(241)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Integer Player_GetActiveSquadCount( PlayerID player )  
---  
|  Returns the current number of active squads the player has.  
| _Source:_[[LuaPlayer.cpp
(379)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Void Player_GetAllEntitiesNearMarker( PlayerID playerId, String egroupName,
String markerName )  
---  
|  Add all players entities that are in proximity to a marker into a squad
group. Group will be created if it doesnt already exist.  The proximity of a
marker is set in the mission editor.  
| _Source:_[[Player.scar
(271)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Player.scar)  
  
Void Player_GetAllEntitiesNearPos( PlayerID p, String egroupName, Position
pos, Real proximity )  
---  
|  Add all players entities that are in proximity to a position into an entity
group. Group will be created if it doesnt already exist.  
| _Source:_[[LuaPlayer.cpp
(600)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Void Player_GetAllSquadsNearMarker( PlayerID playerId, String squadgroupName,
String markerName )  
---  
|  Add all players squads that are in proximity to a marker into a squad
group. Group will be created if it doesnt already exist.  The proximity of a
marker is set in the mission editor.  
| _Source:_[[Player.scar
(258)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Player.scar)  
  
Void Player_GetAllSquadsNearPos( PlayerID p, String sgroupName, Position pos,
Real proximity )  
---  
|  Add all players squads that are in proximity to a point into a squad group.
Group will be created if it doesnt already exist.  
| _Source:_[[LuaPlayer.cpp
(642)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Integer Player_GetBlueprintCount( PlayerID player, String blueprintname )  
---  
|  Returns the number of buidlings/sqauds with blueprints owned by a player
blueprint name can be a squad blueprint OR an entity blueprint  
| _Source:_[[Player.scar
(478)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Player.scar)  
  
Integer Player_GetBuildingsCount( PlayerID playerId )  
---  
|  Returns the total number of buildings owned by this player.  
| _Source:_[[Player.scar
(139)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Player.scar)  
  
Integer Player_GetBuildingsCountExcept( PlayerID playerId, Table exceptions )  
---  
|  Returns the total number of buildings owned by this player (with
exclusions).  
| _Source:_[[Player.scar
(161)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Player.scar)  
  
Integer Player_GetBuildingsCountOnly( PlayerID playerId, Table building_names
)  
---  
|  Returns the number of buildings owned by this player (inclusive).  
| _Source:_[[Player.scar
(197)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Player.scar)  
  
Integer Player_GetBuildingSpawnedCount( PlayerID player )  
---  
|  Returns the current number of spawned buildings the player has.  
| _Source:_[[LuaPlayer.cpp
(372)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Integer Player_GetCurrentSquadCap( PlayerID player, Integer capType )  
---  
|  Use capType CT_SquadCap to get current squad cap or CT_Support to get
current support cap.  
| _Source:_[[LuaPlayer.cpp
(1017)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
LocString Player_GetDisplayName( PlayerID player )  
---  
|  Returns the players UI name.  
| _Source:_[[LuaPlayer.cpp
(1054)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Integer Player_GetEntityCount( PlayerID player )  
---  
|  Returns the number of entities a player currently owns  
| _Source:_[[LuaPlayer.cpp
(358)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
String Player_GetEntityName( PlayerID player, Integer index )  
---  
|  Returns the name of an entity a player currently owns  
| _Source:_[[LuaPlayer.cpp
(504)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Integer Player_GetID( PlayerID player )  
---  
|  Returns the id of the player  
| _Source:_[[LuaPlayer.cpp
(1029)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Integer Player_GetMaxSquadCap( PlayerID player, Integer capType )  
---  
|  Use capType CT_SquadCap to get max squad cap or CT_Support to get max
support cap.  
| _Source:_[[LuaPlayer.cpp
(1023)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Integer Player_GetNumStrategicObjectives( PlayerID p )  
---  
|  Returns the number of strategic objectives this player owns  
| _Source:_[[LuaPlayer.cpp
(677)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Integer Player_GetNumStrategicPoints( PlayerID p )  
---  
|  Returns the number of strategic points with blueprint strategic_point_flag  
| _Source:_[[LuaPlayer.cpp
(574)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Integer Player_GetRace( PlayerID player )  
---  
|  Returns the race index for the given player.  
| _Source:_[[LuaPlayer.cpp
(283)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
String Player_GetRaceName( PlayerID player )  
---  
|  Returns the ME name of the race for a given player.  
| _Source:_[[LuaPlayer.cpp
(276)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Integer Player_GetRelationship( PlayerID player1, PlayerID player2 )  
---  
|  Returns the relationship between 2 players. Possible relationships are
R_ENEMY, R_ALLY, R_NEUTRAL, R_UNDEFINED.  
| _Source:_[[LuaPlayer.cpp
(331)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Integer Player_GetResearchState( PlayerID player, String researchName )  
---  
|  Returns RS_Locked,RS_Available,RS_Researching or RS_Complete  RS_Locked -
Research is restricted or not yet available.  
RS_Researching - Research is queued up in one of the players buildings.  
RS_Complete - Research has been granted or completed.  
RS_Available - Research is available to build in one or more of the players
buildings  
| _Source:_[[LuaPlayer.cpp
(1082)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Real Player_GetResource( PlayerID player, Integer resourceType )  
---  
|  Returns the amount of resources a given player has. Possible resource types
are RT_Requisition, RT_Power, RT_Pop  
| _Source:_[[LuaPlayer.cpp
(549)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Integer Player_GetSquadCount( PlayerID player )  
---  
|  Returns the number of squads a player currently owns  
| _Source:_[[LuaPlayer.cpp
(498)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Position Player_GetStartPosition( PlayerID player )  
---  
|  Returns the starting position for a given player  
| _Source:_[[LuaPlayer.cpp
(1060)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Void Player_GetStrategicPoints( PlayerID player, EGroupID egroup )  
---  
|  Add all of a players strategic points to a egroup  
| _Source:_[[LuaPlayer.cpp
(700)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Integer Player_GetTeam( PlayerID p )  
---  
|  Get the team a player is on  
| _Source:_[[LuaPlayer.cpp
(325)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Integer Player_GetUnitCount( PlayerID player )  
---  
|  Returns the current number of units the player has.  
| _Source:_[[LuaPlayer.cpp
(352)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Integer Player_GetUnitSpawnedCount( PlayerID player )  
---  
|  Returns the current number of spawned units the player has.  
| _Source:_[[LuaPlayer.cpp
(365)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Void Player_GrantResearch( PlayerID player, String researchName )  
---  
|  Grants and applies a research item to a given player  
| _Source:_[[LuaPlayer.cpp
(1035)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Integer Player_HasBuildingsExcept( PlayerID playerId, Table exceptions )  
---  
|  Returns true if this player owns any buildings. (with exclusions).  
| _Source:_[[Player.scar
(58)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Player.scar)  
  
Integer Player_HasBuildingType( PlayerID playerId, Blueprint
building_blueprint )  
---  
|  Returns true if this player owns any of the indicated building type and
they are fully constructed  
| _Source:_[[Player.scar
(112)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Player.scar)  
  
Integer Player_HasSquadsExcept( PlayerID playerId, Table exceptions )  
---  
|  Returns true if this player owns any squads (with exclusions).  
| _Source:_[[Player.scar
(85)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Player.scar)  
  
Void Player_IncreasePopCap( PlayerID playerId, Integer maxcap )  
---  
|  Increases the ork pop cap using a modifier  
| _Source:_[[Player.scar
(363)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Player.scar)  
  
Boolean Player_IsAlive( PlayerID player )  
---  
|  Returns true if player is still alive and false if player is dead. Will
error if playerIdx is an invalid index.  
| _Source:_[[LuaPlayer.cpp
(337)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Boolean Player_IsAllied( PlayerID playerId1, PlayerID playerId2 )  
---  
|  Returns true if the players are allied and false if they are not.  
| _Source:_[[Player.scar
(49)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Player.scar)  
  
Boolean Player_IsAnnihilated( PlayerID player )  
---  
|  A player is totally annihilated when they have no 'killable' squads or
entities.  A killable squad or entity is any squad or entity with health
(captured strategic points do not count)  
| _Source:_[[LuaPlayer.cpp
(1158)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Void Player_Kill( PlayerID player )  
---  
|  Kill a player and reveals their FOW. Will error if playerIdx is an invalid
index.  
| _Source:_[[LuaPlayer.cpp
(343)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Boolean Player_OwnsEGroup( PlayerID playerID, EGroupID egroupID )  
---  
|  Returns true if a given player exculsivley owns all items in a group  
| _Source:_[[Player.scar
(430)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Player.scar)  
  
Boolean Player_OwnsSGroup( PlayerID playerID, SGroupID sgroupID )  
---  
|  Returns true if a given player exculsivley owns all items in a group  
| _Source:_[[Player.scar
(449)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Player.scar)  
  
Void Player_RestrictAbility( PlayerID player, String abilityName )  
---  
|  Restricts an ability for a player.  
| _Source:_[[LuaPlayer.cpp
(810)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Void Player_RestrictAddOn( PlayerID player, String name )  
---  
|  Restrict an addon for a player  
| _Source:_[[LuaPlayer.cpp
(776)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Void Player_RestrictAddOnList( PlayerID id, StringTable list )  
---  
|  Restrict a list of names.  list should contain an array of strings to
restrict.  
| _Source:_[[Player.scar
(381)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Player.scar)  
  
Void Player_RestrictBuilding( PlayerID player, String name )  
---  
|  Restricts a building for a player.  
| _Source:_[[LuaPlayer.cpp
(743)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Void Player_RestrictBuildingList( PlayerID id, StringTable list )  
---  
|  Restrict a list of names.  list should contain an array of strings to
restrict.  
| _Source:_[[Player.scar
(391)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Player.scar)  
  
Void Player_RestrictEntityAbility( PlayerID player, String abilityName, String
blueprint )  
---  
|  Restricts an ability for an entity blueprint for a player.  
| _Source:_[[LuaPlayer.cpp
(825)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Void Player_RestrictResearch( PlayerID player, String name )  
---  
|  Restricts a research item for a player  
| _Source:_[[LuaPlayer.cpp
(726)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Void Player_RestrictResearchList( PlayerID id, StringTable list )  
---  
|  Restrict a list of names.  list should contain strings of research to
restrict.  
| _Source:_[[Player.scar
(401)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Player.scar)  
  
Void Player_RestrictSquad( PlayerID player, String name )  
---  
|  Restricts a squad for a player.  
| _Source:_[[LuaPlayer.cpp
(760)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Void Player_RestrictSquadAbility( PlayerID player, String abilityName, String
blueprint )  
---  
|  Restricts an ability for a squad blueprint for a player.  
| _Source:_[[LuaPlayer.cpp
(848)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Void Player_RestrictSquadList( PlayerID id, StringTable list )  
---  
|  Restrict a list of names.  list should contain an array of strings to
restrict.  
| _Source:_[[Player.scar
(421)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Player.scar)  
  
Void Player_RestrictWeapon( PlayerID player, String name )  
---  
|  Restrict a weapon for a player.  
| _Source:_[[LuaPlayer.cpp
(793)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Void Player_SetAllResources( PlayerID player, Real req, Real power, Real pop )  
---  
|  Sets the Requisition, Power and Pop for the player. Pass in a 'nil' value
instead of a Real amount to skip the associated Resource Type. Ignores income
cap and resource sharing.  Leaving one Real amount off will automatically skip
setting RT_Pop. Leaving two Real amounts off will skip RT_Power and RT_Pop.  
| _Source:_[[WXPScarUtil.scar
(126)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
Void Player_SetMaxPopulationRes( PlayerID pPlayer, Integer maxCap )  
---  
|  Sets the maximum population resource for the player.  This value is
absolute - any modifiers are capped to this value.  
| _Source:_[[LuaPlayer.cpp
(312)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Void Player_SetMaxSquadCap( PlayerID pPlayer, Integer maxCap )  
---  
|  Sets the maximum squad cap for the player.  This value is absolute - any
modifiers are capped to this value.  
| _Source:_[[LuaPlayer.cpp
(292)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Void Player_SetMaxSupportCap( PlayerID pPlayer, Integer maxCap )  
---  
|  Sets the maximum support cap for the player.  This value is absolute - any
modifiers are capped to this value.  
| _Source:_[[LuaPlayer.cpp
(302)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Void Player_SetResource( PlayerID player, Integer resourceType, Real amt )  
---  
|  Set the resource amount for a given player. Ignores income cap and resource
sharing.  Possible resource types are RT_Requisition, RT_Power, RT_Pop.  
  
| _Source:_[[LuaPlayer.cpp
(517)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Void Player_SetSquadCap( PlayerID playerId, Integer maxcap )  
---  
|  Sets the current squad cap for the player.  Note that any modifiers that
adjust the current squad cap will be applied on top of this. Also note that
the current squad cap cannot go higher than the max squad cap.  
| _Source:_[[Player.scar
(341)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Player.scar)  
  
Void Player_SetSupportCap( PlayerID playerId, Integer cap )  
---  
|  Sets the current support cap for a player.  Note that any modifiers that
adjust the current support cap will be applied on top of this. Also note, the
current support cap cannot go higher than the max support cap.  
| _Source:_[[Player.scar
(317)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Player.scar)  
  
Void Player_SetTeam( PlayerID p, Integer team_id )  
---  
|  Put a player in a team. Use TEAM_NEUTRAL as the team_id to set the player
as neutral  
| _Source:_[[LuaPlayer.cpp
(319)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Void Player_UnRestrictAbility( PlayerID player, String abilityName )  
---  
|  Unrestricts an ability for the player.  
| _Source:_[[LuaPlayer.cpp
(955)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Void Player_UnRestrictAddOn( PlayerID player, String name )  
---  
|  Unrestricts an addon for a player  
| _Source:_[[LuaPlayer.cpp
(921)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Void Player_UnRestrictBuilding( PlayerID player, String name )  
---  
|  Unrestricts a building for a player.  
| _Source:_[[LuaPlayer.cpp
(888)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Void Player_UnRestrictEntityAbility( PlayerID player, String abilityName,
String blueprint )  
---  
|  Unrestricts an ability for an entity blueprint for the player.  
| _Source:_[[LuaPlayer.cpp
(971)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Void Player_UnRestrictResearch( PlayerID player, String name )  
---  
|  Unrestricts a research item for a player  
| _Source:_[[LuaPlayer.cpp
(871)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Void Player_UnRestrictResearchList( PlayerID id, StringTable list )  
---  
|  Unrestricts a list of names.  List should contain an array of research to
restrict.  
| _Source:_[[Player.scar
(411)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Player.scar)  
  
Void Player_UnRestrictSquad( PlayerID player, String name )  
---  
|  Unrestricts a squad for a player.  
| _Source:_[[LuaPlayer.cpp
(905)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Void Player_UnRestrictSquadAbility( PlayerID player, String abilityName,
String blueprint )  
---  
|  Unrestricts an ability for a squad blueprint for the player.  
| _Source:_[[LuaPlayer.cpp
(994)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Void Player_UnRestrictWeapon( PlayerID player, String name )  
---  
|  Unrestricts a weapon for a player.  
| _Source:_[[LuaPlayer.cpp
(938)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaPlayer.cpp)  
  
Util_GetStrategicPoints( Integer strategicpoint_type, PlayerID playerID,
String groupname )  
---  
|  Adds all the points owned by a given player into a given group. use types
SPT_StrategicPoint SPT_StrategicObjective or SPT_Relic  Pass in a playerID of
nil to get all relics owned by the world  
| _Source:_[[Player.scar
(516)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Player.scar)  
  
**Production**  
---  
**Functions**  
  
Void Prod_AddAddOnToList( String addonname, LuaTable list )  
---  
|  Adds a add-on item to a production list table.  
| _Source:_[[Production.scar
(64)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Production.scar)  
  
Void Prod_AddResearchToList( String researchname, LuaTable list )  
---  
|  Adds a research item to a production list table.  
| _Source:_[[Production.scar
(57)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Production.scar)  
  
Void Prod_AddSquadToList( String blueprintname, LuaTable list )  
---  
|  Adds a squad item to a production list table.  
| _Source:_[[Production.scar
(71)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Production.scar)  
  
Boolean Prod_DoesListContainAddOn( String addonname, LuaTable list )  
---  
|  Returns true if a production list contains the given add-on item  
| _Source:_[[Production.scar
(86)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Production.scar)  
  
Boolean Prod_DoesListContainResearch( String researchname, LuaTable list )  
---  
|  Returns true if a production list contains the given research item  
| _Source:_[[Production.scar
(79)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Production.scar)  
  
Boolean Prod_DoesListContainSquad( String blueprintname, LuaTable list )  
---  
|  Returns true if a production list contains the given squad item  
| _Source:_[[Production.scar
(93)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Production.scar)  
  
Void Prod_GetPlayerProductionList( PlayerID playerId, LuaTable list )  
---  
|  Gets everything a given player currently has in production.  See
Prod_GetProductionList for more info.  
| _Source:_[[Production.scar
(134)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Production.scar)  
  
Void Prod_GetProductionList( String egroupname, LuaTable list )  
---  
|  Checks all entities to see if they're production-capable and if so, adds
their queued items to a Production Table.  Use Prod_DoesListContainSquad etc
to query the resulting production table.  
  
Example:  
local ProductionTable = { }  
Prod_GetProductionList( "GRP_ANYENTITYGROUP", ProductionTable )  
if(Prod_DoesListContainSquad("chaos_marine_squad", ProductionTable) then  
\-- There is a building in GRP_ANYENTITYGROUP that is currently producing a
space marine Squad_CanSeeEntity  
end  
| _Source:_[[Production.scar
(109)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Production.scar)  
  
Boolean Prod_IsPlayerConstructing( PlaierID playerId, String buildingname )  
---  
|  Returns true the players henchmen are currently constructing a building
with given blueprintname.  Note: If you find that you are calling this
function for tons of different buildings, we should change this function to
take a constuction list (similar to the way production lists are handled)  
| _Source:_[[Production.scar
(198)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Production.scar)  
  
Boolean Prod_IsPlayerProducing( PlayerID playerId, LuaTable list, Boolean all
)  
---  
|  Returns true if the player is producing all or any items in a production
table. See Prod_IsProducing for more info.  
| _Source:_[[Production.scar
(142)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Production.scar)  
  
Boolean Prod_IsProducing( String egroupname, LuaTable list, Boolean all )  
---  
|  Returns true if buildings in a entity group are producing ALL or ANY items
in a given production table.  Use Prod_AddSquadToList etc to add entries to
the given production list.  
  
Example:  
local ProductionTable = { }  
Prod_AddSquadToList( "chaos_squad_cultist", list )  
Prod_AddSquadToList( "chaos_squad_cultist", list )  
Prod_AddSquadToList( "chaos_squad_defiler", list )  
if( Prod_IsProducing( "GRP_ANYENTITYGROUP", ProcutionTable, true ) then  
\-- Of all the buildings in GRP_ANYENTITYGROUP, they are producing 2 cultists
and a defiler.  
end  
| _Source:_[[Production.scar
(160)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Production.scar)  
  
**Proximity**  
---  
**Functions**  
  
Boolean Prox_AllEntitiesNearMarker( String groupname, String markername )  
---  
|  Returns true if ALL entities in a group are in proximity to a marker.  The
proximity of a marker can only be set in the mission editor.  
| _Source:_[[Proximity.scar
(243)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Proximity.scar)  
  
Boolean Prox_AllSquadsNearMarker( String groupname, String markername )  
---  
|  Returns true if ALL squads in a group are in proximity to a marker.  The
proximity of a marker can only be set in the mission editor.  
| _Source:_[[Proximity.scar
(207)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Proximity.scar)  
  
Boolean Prox_AnyEntityNearMarker( String groupname, String markername )  
---  
|  Returns true if ANY entity from a group are in proximity to a marker.  The
proximity of a marker can only be set in the mission editor.  
| _Source:_[[Proximity.scar
(261)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Proximity.scar)  
  
Boolean Prox_AnySquadNearMarker( String groupname, String markername )  
---  
|  Returns true if ANY squads from a group are in proximity to a marker.  The
proximity of a marker can only be set in the mission editor.  
| _Source:_[[Proximity.scar
(225)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Proximity.scar)  
  
Real Prox_EGroupEGroup( String groupname1, String groupname2, ProxType
checktype )  
---  
|  Returns the distance between two entity groups. use checktype
PROX_SHORTEST, PROX_LONGEST, or PROX_CENTER.  If check is PROX_SHORTEST this
will return the shortest distance between the two groups.  
If check is PROX_LONGEST this will return the longest distance between the two
groups.  
If check is PROX_CENTER this will return the distance between the two groups
centers.  
  
| _Source:_[[Proximity.scar
(117)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Proximity.scar)  
  
Real Prox_EGroupSGroup( String egroupname, String sgroupname, ProxType
checktype )  
---  
|  Returns the distance between an entity group and a squad group. use
checktype PROX_SHORTEST, PROX_LONGEST, or PROX_CENTER.  If check is
PROX_SHORTEST this will return the shortest distance between the two groups.  
If check is PROX_LONGEST this will return the longest distance between the two
groups.  
If check is PROX_CENTER this will return the distance between the two groups
centers.  
  
| _Source:_[[Proximity.scar
(140)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Proximity.scar)  
  
Boolean Prox_EntitiesInProximityOfEntities( String egroupname1, String
egroupname2, Real proximity, Boolean all )  
---  
|  Checks if ALL or ANY entities are in proximity of a given entity group.
Set "all" to true to check that ALL entities are in proximity, or set "all" to
false to check for ANY.  
| _Source:_[[Proximity.scar
(395)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Proximity.scar)  
  
Real Prox_MarkerEGroup( String markername, String egroupname, ProxType
checktype )  
---  
|  Returns the distance between a marker and an entity group. use checktype
PROX_SHORTEST, PROX_LONGEST, or PROX_CENTER.  If check is PROX_SHORTEST this
will return the shortest distance between the two groups.  
If check is PROX_LONGEST this will return the longest distance between the two
groups.  
If check is PROX_CENTER this will return the distance between the two groups
centers.  
  
| _Source:_[[Proximity.scar
(163)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Proximity.scar)  
  
Real Prox_MarkerSGroup( String markername, String sgroupname, ProxType
checktype )  
---  
|  Returns the distance between a marker and a squad group. use checktype
PROX_SHORTEST, PROX_LONGEST, or PROX_CENTER.  If check is PROX_SHORTEST this
will return the shortest distance between the two groups.  
If check is PROX_LONGEST this will return the longest distance between the two
groups.  
If check is PROX_CENTER this will return the distance between the two groups
centers.  
  
| _Source:_[[Proximity.scar
(186)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Proximity.scar)  
  
Boolean Prox_PlayerEntitiesInProximityOfEntities( PlayerID playerId, String
egroupname, Real proximity, Boolean all )  
---  
|  Checks if ALL or ANY players squads are in proximity of a given entity
group.  Set "all" to true to check that ALL entities are in proximity, or set
"all" to false to check for ANY.  
| _Source:_[[Proximity.scar
(356)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Proximity.scar)  
  
Boolean Prox_PlayerEntitiesInProximityOfPlayerSquads( PlayerID playerId1,
PlayerID playerId2, Real proximity, Boolean all )  
---  
|  Checks if ALL or ANY players entities are in proximity of a given squad
group.  Set "all" to true to check that ALL entities are in proximity, or set
"all" to false to check for ANY.  
| _Source:_[[Proximity.scar
(343)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Proximity.scar)  
  
Boolean Prox_PlayerEntitiesInProximityOfSquads( PlayerID playerId, String
sgroupname, Real proximity, Boolean all )  
---  
|  Checks if ALL or ANY players entities are in proximity of a given squad
group.  Set "all" to true to check that ALL entities are in proximity, or set
"all" to false to check for ANY.  
| _Source:_[[Proximity.scar
(304)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Proximity.scar)  
  
Boolean Prox_PlayerSquadsInProximityOfEntities( PlayerID playerId, String
sgroupname, Real proximity, Boolean all )  
---  
|  Checks if ALL or ANY players squads are in proximity of a given entity
group.  Set "all" to true to check that ALL squads are in proximity, or set
"all" to false to check for ANY.  
| _Source:_[[Proximity.scar
(291)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Proximity.scar)  
  
Boolean Prox_PlayerSquadsInProximityOfPlayerEntities( PlayerID playerId1,
PlayerID playerId2, Real proximity, Boolean all )  
---  
|  Checks if ALL or ANY players squads are in proximity of a given players
entities.  Set "all" to true to check that ALL squads are in proximity, or set
"all" to false to check for ANY.  
| _Source:_[[Proximity.scar
(330)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Proximity.scar)  
  
Boolean Prox_PlayerSquadsInProximityOfPlayerSquads( PlayerID playerId1,
PlayerID playerId2, Real proximity, Boolean all )  
---  
|  Checks if ALL or ANY players squads are in proximity of a given players
squads.  Set "all" to true to check that ALL squads are in proximity, or set
"all" to false to check for ANY.  
| _Source:_[[Proximity.scar
(317)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Proximity.scar)  
  
Boolean Prox_PlayerSquadsInProximityOfSquads( PlayerID playerId, String
sgroupname, Real proximity, Boolean all )  
---  
|  Checks if ALL or ANY players squads are in proximity of a given squad
group.  Set "all" to true to check that ALL squads are in proximity, or set
"all" to false to check for ANY.  
| _Source:_[[Proximity.scar
(278)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Proximity.scar)  
  
Real Prox_SGroupSGroup( String groupname1, String groupname2, ProxType
checktype )  
---  
|  Returns the distance between two squad groups. use checktype PROX_SHORTEST,
PROX_LONGEST, or PROX_CENTER.  If check is PROX_SHORTEST this will return the
shortest distance between the two groups.  
If check is PROX_LONGEST this will return the longest distance between the two
groups.  
If check is PROX_CENTER this will return the distance between the two groups
centers.  
  
| _Source:_[[Proximity.scar
(94)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Proximity.scar)  
  
Boolean Prox_SquadsInProximityOfEntities( String sgroupname, String
egroupname, Real proximity, Boolean all )  
---  
|  Checks if ALL or ANY squads are in proximity of a given entity group.  Set
"all" to true to check that ALL squads are in proximity, or set "all" to false
to check for ANY.  
| _Source:_[[Proximity.scar
(382)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Proximity.scar)  
  
Boolean Prox_SquadsInProximityOfSquads( String sgroupname1, String
sgroupname2, Real proximity, Boolean all )  
---  
|  Checks if ALL or ANY squads are in proximity of a given squad group.  Set
"all" to true to check that ALL squads are in proximity, or set "all" to false
to check for ANY.  
| _Source:_[[Proximity.scar
(369)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Proximity.scar)  
  
**Setup**  
---  
**Functions**  
  
PlayerID Setup_Player( Integer playerIndex, String playerName, String
playerRace, Integer team )  
---  
|  Initializes the all of the players settings in one function and returns the
playerID.  In most cases you will call this function from OnGameSetup and
store the returned playerId in a global variable. The player index should be
in the range [0 , (numPlayers-1)].  
  
Valid player races are the shortnames of the race attrib files.  
  
Example:  
function OnGameSetup( )  
g_player1 = Setup_Player(0, "PlayerDisplayName", "ork_race", 1)  
\-- g_player2 and g_player3 will be on the same team (allies)  
g_player2 = Setup_Player(1, "$20000", "space_marine_race", 2)  
g_player3 = Setup_Player(2, "$20001", "eldar_race", 2)  
end  
| _Source:_[[Setup.scar
(43)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Setup.scar)  
  
**Sound**  
---  
**Functions**  
  
Void Playlist_Manager( SoundChannel channel, LuaConfig::RefTable tracksTable,
Boolean sequential, Boolean looping, LuaConfig::RefTable silenceTable )  
---  
|  Adds a set of tracks to the requested playlist channel, sets how the next
track to be played will be chosen, ordered (true) or random (false), and sets
silence intervals between tracks for the requested playlist channel.  Example:  
Valid sound channels are either PC_Music or PC_Ambient  
This utility function should be called once per channel  
  
local tracksTable = {"music_track1", "music_track2"}  
Must use valid music or ambient track names from the
\Warhammer\DataGeneric\W40k\Sound\Music or
\Warhammer\DataGeneric\WXP\Sound\Music directory  
  
local silenceTable = {5, 20}  
This example would set a random time of as little as 5 seconds but no more
than 20 seconds between each track.  
  
The function call could look something like:  
t_music = {"music_theme_chaos_01", "music_ork_theme", "music_coming_of_chaos"
}  
Playlist_Manager( PC_Music, t_music, true , {20, 40})  
  
  
| _Source:_[[WXPScarUtil.scar
(97)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
Integer Sound_Play( String name )  
---  
|  Plays a sound from the Data:Sound folder. Use the path relative to Sound
folder without the file extension.  Returns a soundID you can use to stop the
sound etc.  
Example:  
  
local id = Sound_Play( "Speech/SpaceMarine/AddOnComplete" )  
Sound_Stop( id )  
| _Source:_[[LuaSound.cpp
(84)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaSound.cpp)  
  
Void Sound_PlaylistAddTrack( SoundChannel channel, String track )  
---  
|  Add track to the requested playlist channel.  Valid channel values:
PC_Music or PC_Ambient  
Valid tracks are the sound files from the Data:Sound/Music folder, without the
file extension.  
| _Source:_[[LuaSound.cpp
(215)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaSound.cpp)  
  
Void Sound_PlaylistClear( SoundChannel channel )  
---  
|  Removes all tracks from the requested playlist channel.  Valid channel
values: PC_Music or PC_Ambient  
| _Source:_[[LuaSound.cpp
(207)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaSound.cpp)  
  
Void Sound_PlaylistMute( SoundChannel channel )  
---  
|  Mutes playlist channel down to specified volume.  Valid channel values:
PC_Music or PC_Ambient  
| _Source:_[[LuaSound.cpp
(253)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaSound.cpp)  
  
Void Sound_PlaylistPlayNow( SoundChannel channel, String track )  
---  
|  Play specified track right now.  Valid channel values: PC_Music or
PC_Ambient  
| _Source:_[[LuaSound.cpp
(270)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaSound.cpp)  
  
Void Sound_PlaylistSetorder( SoundChannel channel, Boolean sequential )  
---  
|  Set how the next track to be played will be chosen, ordered (true) or
random (false)  Valid channel values: PC_Music or PC_Ambient  
| _Source:_[[LuaSound.cpp
(241)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaSound.cpp)  
  
Void Sound_PlaylistSetSilence( SoundChannel channel, Real min, Real max )  
---  
|  Set silence intervals between tracks for the requested playlist channel.
the actual interval time will be randomly chosen between min and max, where
min is greater of equal to 0, and min is less than of equal to max  Valid
channel values: PC_Music or PC_Ambient  
| _Source:_[[LuaSound.cpp
(227)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaSound.cpp)  
  
Void Sound_PlaylistStart( SoundChannel channel )  
---  
|  Starts playing requested playlist channel.  Valid channel values: PC_Music
or PC_Ambient  
| _Source:_[[LuaSound.cpp
(193)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaSound.cpp)  
  
Void Sound_PlaylistStop( SoundChannel channel )  
---  
|  Stops playing requested playlist channel.  Valid channel values: PC_Music
or PC_Ambient  
| _Source:_[[LuaSound.cpp
(200)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaSound.cpp)  
  
Void Sound_PlaylistUnMute( SoundChannel channel )  
---  
|  Restores muted playlist channel.  Valid channel values: PC_Music or
PC_Ambient  
| _Source:_[[LuaSound.cpp
(260)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaSound.cpp)  
  
Void Sound_PlayStinger( String track )  
---  
|  Play specified stinger right now.  While a stinger is playing, the music
track is muted but keeps playing  
| _Source:_[[LuaSound.cpp
(277)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaSound.cpp)  
  
Void Sound_SetSoundVolume( Integer soundID, Real volume, Real fadeTime )  
---  
|  Changes the volume of a sound that was started using Sound_Play.  Use the
soundID returned from Sound_Play. Volume should have range [0.0, 1.0] and
fadeTime should be greater or equal to zero.  
| _Source:_[[LuaSound.cpp
(118)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaSound.cpp)  
  
Void Sound_SetVolumeModifierAmbient( Real multiplier )  
---  
|  Sets a multiply modifier for the ambient sound volume  The modifiers must
be in the [0.0, 1.0] range  
| _Source:_[[LuaSound.cpp
(139)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaSound.cpp)  
  
Void Sound_SetVolumeModifierMusic( Real multiplier )  
---  
|  Sets a multiply modifier for the music volume  The modifiers must be in the
[0.0, 1.0] range  
| _Source:_[[LuaSound.cpp
(151)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaSound.cpp)  
  
Void Sound_SetVolumeModifierSfx( Real multiplier )  
---  
|  Sets a multiply modifier for the sfx volume  The modifiers must be in the
[0.0, 1.0] range  
| _Source:_[[LuaSound.cpp
(163)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaSound.cpp)  
  
Void Sound_SetVolumeModifierVoice( Real multiplier )  
---  
|  Sets a multiply modifier for the voice volume  The modifiers must be in the
[0.0, 1.0] range  
| _Source:_[[LuaSound.cpp
(175)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaSound.cpp)  
  
Void Sound_Stop( Integer soundID )  
---  
|  Stops a sound that was started using Sound_Play.  Use the soundID returned
from Sound_Play.  
| _Source:_[[LuaSound.cpp
(107)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaSound.cpp)  
  
Void Sound_VolumeModifiersReset( Void )  
---  
|  Resets the volume modifiers  
| _Source:_[[LuaSound.cpp
(186)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaSound.cpp)  
  
**Squad**  
---  
**Functions**  
  
Squad *Squad_GetSquadFromGameID( Integer id )  
---  
|  The SquadID for the given unique squad id. Return nil if id is invalid.
NOTE: This function is for internal use only and shouldn't be called in Scar
code.  
| _Source:_[[LuaSquad.cpp
(143)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaSquad.cpp)  
  
Void SGroup_Add( SGroupID group, SquadID squadron )  
---  
|  Adds an squadron to the end of a group if the group doesnt already have it.  
| _Source:_[[LuaGroup.cpp
(449)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Void SGroup_AddGroup( SGroupID group, SGroupID grouptoadd )  
---  
|  Same as EGroup_AddGroup. Note: You cannot mix squad groups and entity
groups.  
| _Source:_[[LuaGroup.cpp
(431)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Void SGroup_AddLeaders( String sgroupname )  
---  
|  Adds a leader to all squads in a group that can take a leader.  This
function will bypass all cost and queue prereqs  
| _Source:_[[Groups.scar
(933)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Void SGroup_AddLeadersAtIndex( String sgroupname, Integer leaderIndex )  
---  
|  Adds a leader at the given index to all squads in a group that can take a
leader.  This function will bypass all cost and queue prereqs  
| _Source:_[[WXPGroups.scar
(147)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPGroups.scar)  
  
Boolean SGroup_CanSeeSGroup( String sgroupname, String targetegroupname,
Boolean all )  
---  
|  Returns true if ALL or ANY squads in a group can see ALL or ANY squads in a
target sgroup.  
| _Source:_[[Groups.scar
(654)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Void SGroup_Check_DestroyAllSquads( String squadgroupName )  
---  
|  Pass in a string of a sgroup. If the group exists, any squads within that
group will be destroyed. If the group does not exist or if the group is empty
there will be no result.  The sgroupname is not deleted, it will still exist
once the members are destroyed  
| _Source:_[[WXPScarUtil.scar
(73)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
Boolean SGroup_CheckActiveCommand( String groupname, Integer cmd, Boolean all
)  
---  
|  Returns true if ALL or ANY items in a group have the given active command
See Squad_GetActiveCommand for valid command types  
| _Source:_[[Groups.scar
(1045)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Void SGroup_Clear( SGroupID sgroup )  
---  
|  Removes all entities from a group.  
| _Source:_[[LuaGroup.cpp
(425)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Boolean SGroup_Compare( SGroupID group1, SGroupID group2 )  
---  
|  Returns true if the contents of the two groups are equal. Order of the
entities does not matter.  
| _Source:_[[LuaGroup.cpp
(443)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Boolean SGroup_ContainsBlueprints( SGroupID sgroup, LuaConfig::RefTable
blueprintTable, Boolean all )  
---  
|  Check if a group contains ALL or ANY of the items in a blueprint table.
This function will validate all blueprint names.  
Set all to true to check for all blueprints in the blueprintTable or set to
false to check for any.  
A blueprint table containing two marines and a bloodthirster looks like so:  
BlueprintTable = {  
{ name = "chaos_marine_squad", count = 2 }  
{ name = "chaos_squad_bloodthirster", count = 1 }  
}  
  
You could also call Util_MakeBlueprintTable:  
BlueprintTable = Util_MakeBlueprintTable( "chaos_marine_squad",
"chaos_marine_squad", "chaos_squad_bloodthirster")  
  
This function will take care of setting up the table for you.  
| _Source:_[[LuaGroup.cpp
(228)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaGroup.cpp)  
  
Boolean SGroup_ContainsSquad( SGroupID sgroup, SquadID squad )  
---  
|  Returns true if an sgroup contains a given squad  
| _Source:_[[LuaGroup.cpp
(641)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Boolean SGroup_ContainsWeaponBlueprints( String groupname, String weaponname,
Integer count, Boolean all )  
---  
|  Check if all or any squads in a group contain (at least) the given number
of weapon blueprints  
| _Source:_[[Groups.scar
(1061)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Integer SGroup_Count( SGroupID sgroup )  
---  
|  Returns the total number of spawned and despawned squads in a group.  
| _Source:_[[LuaGroup.cpp
(407)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Integer SGroup_CountDeSpawned( SGroupID sgroup )  
---  
|  Returns the number of despawned squads in a group.  
| _Source:_[[LuaGroup.cpp
(419)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Integer SGroup_CountLeaders( String groupName )  
---  
|  Counts the number of leaders in all squads in the specified group  
| _Source:_[[Groups.scar
(892)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Integer SGroup_CountSpawned( SGroupID sgroup )  
---  
|  Returns the number of spawned squads in a group.  
| _Source:_[[LuaGroup.cpp
(413)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
SGroupID SGroup_Create( String name )  
---  
|  Returns a new squadron group with the given name.  Squad groups are used
for all units and vehicles. You can issue orders such as move and attack to an
entire squad group. If you want a group for buildings or objects such as
trees, use an EntityGroup instead.  
Note that you are allowed to have unamed squadgroups or squadgroups with the
samename. Be careful not to create duplicates of your squad group when you
dont intend to. To be safe, you can check if the SquadGroup you want to create
exists using SGroup_Exists( )  
| _Source:_[[LuaGroup.cpp
(366)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
SGroupID SGroup_CreateIfNotFound( String name )  
---  
|  Find a squad group from name. Creates a new one with given name if it
doesnt exist.  
| _Source:_[[Groups.scar
(682)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Void SGroup_DeSpawn( String groupname )  
---  
|  Despawn all spawned squads in a group.  
| _Source:_[[Groups.scar
(989)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Void SGroup_Destroy( SGroupID egroup )  
---  
|  Manually destroy a group that you dont need anymore.  
| _Source:_[[LuaGroup.cpp
(386)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Void SGroup_DestroyAllInMarker( String groupname, String markername )  
---  
|  Destroys all items in a group that are in proximity to a given marker.  
| _Source:_[[Groups.scar
(908)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Void SGroup_DestroyAllSquads( String groupname )  
---  
|  Destroys all spawned and despawned squads in a group.  Be careful not to
confuse this with SGroup_Destroy which destroys the group and NOT the squads
it contains. This function will destroy spawned and despawned items in a group  
| _Source:_[[Groups.scar
(805)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Boolean SGroup_Exists( String name )  
---  
|  Returns true if the squad group with the given name exists  
| _Source:_[[LuaGroup.cpp
(517)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Void SGroup_FaceEachOther( String sgroupname1, String sgroupname2 )  
---  
|  Makes two SGroups face each other  
| _Source:_[[Groups.scar
(944)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Void SGroup_FaceMarker( String sgroupname, String markername )  
---  
|  Makes a SGroup face a marker.  
| _Source:_[[Groups.scar
(958)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Void SGroup_FacePosition( SGroupID sgroup, Position pos )  
---  
|  Works like Squad_FacePosition. All Squads will face the same direction,
with the squad the closest to the center determining the direction.  This
function works on spawned squads only.  
| _Source:_[[LuaSimDynamics.cpp
(97)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaSimDynamics.cpp)  
  
Void SGroup_FaceRandom( SGroupID sgroup )  
---  
|  Orders each squad in the group to face a random direction.  
| _Source:_[[LuaSimDynamics.cpp
(133)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaSimDynamics.cpp)  
  
Void SGroup_FaceSGroup( String sgroupname1, String sgroupname2 )  
---  
|  Makes the first SGroup face the second SGroup  
| _Source:_[[Groups.scar
(966)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Boolean SGroup_ForEach( SGroupID sgroup, LuaBinding::StackVarFunction f )  
---  
|  Call a lua function for each item in a group. Function will recieve
(groupid, itemindex, itemid) and should return true to break or false to
continue.  function Rule_Test( )  
local DespawnSquad = function( sgroupid, itemindex, squadID )  
Squad_Despawn( squadID )  
end  
  
SGroup_ForEach( SGroup_FromName("sg_Squads"), DespawnSquad )  
end  
  
This functions iterates over spawned squads only.  
| _Source:_[[LuaGroup.cpp
(635)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Boolean SGroup_ForEachAllOrAny( SGroupID sgroup, Boolean all,
LuaBinding::StackVarFunction f )  
---  
|  Call a lua function for each item in a group. Function will recieve
(groupid, itemindex, itemid) and should return a bool.  This is used for
checking if ALL or ANY items in a group match a given predicate. (eg. Are all
items in a group choas marines)  
This functions iterates over spawned squads only.  
| _Source:_[[LuaGroup.cpp
(581)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Boolean SGroup_ForEachAllOrAnyEx( SGroupID sgroup, Boolean all,
LuaBinding::StackVarFunction f, Boolean spawned, Boolean despawned )  
---  
|  Same as SGroup_ForEachAllOrAny except you have a choice to iterate over
spawned squads, despawned squads, or both.  
| _Source:_[[LuaGroup.cpp
(531)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Boolean SGroup_ForEachEx( SGroupID sgroup, LuaBinding::StackVarFunction f,
Boolean spawned, Boolean despawned )  
---  
|  Same as SGroup_ForEach except you have a choice to iterate over spawned
squads, despawned squads, or both.  
| _Source:_[[LuaGroup.cpp
(587)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Boolean SGroup_ForEachExPosition( SGroupID sgroup,
LuaBinding::StackVarFunction f, Position position, Boolean spawned, Boolean
despawned )  
---  
|  Same as SGroup_ForEach except you have a choice to iterate over spawned
squads, despawned squads, or both and passes the position to the scar
function.  
| _Source:_[[LuaGroup.cpp
(332)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaGroup.cpp)  
  
SGroupID SGroup_FromName( String name )  
---  
|  Find an squadron group with a given name.  
| _Source:_[[LuaGroup.cpp
(392)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Real SGroup_GetAvgHealth( String groupname )  
---  
|  Returns the average health of all units in a squad group as a weighted
percent [0.0, 1.0].  Example: A group of squads with health 20/100 and
100/1000 would return 120/1100 ( approx 11 % )  
| _Source:_[[Groups.scar
(697)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Real SGroup_GetAvgLoadout( String groupname )  
---  
|  Returns the average loadout of all squads in a group as a percent [0.0,
1.0].  Example: A group of squads with loadouts of 4/8 and 1/1 would return
0.75  
| _Source:_[[Groups.scar
(748)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Real SGroup_GetAvgMorale( String groupname )  
---  
|  Returns the average morale of all units in a squad group as a weighted
percent [0.0, 1.0].  Squads that are not affected by morale always have morale
of 1.0. These squads will count towards your total average  
| _Source:_[[Groups.scar
(723)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
SquadID SGroup_GetDeSpawnedSquadAt( SGroupID group, Integer index )  
---  
|  Returns the despawned squad at a certain position in the group.  This is a
one-based index (use index 1 to get the first squad in the group.) It is an
error if index > SGroup_CountDeSpawned().  
| _Source:_[[LuaGroup.cpp
(483)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Boolean SGroup_GetHealthInvulnerable( String groupname, Boolean all )  
---  
|  Check invulnerablity state for ALL or ANY squads in a squad group.  Set all
param to true to check for ALL or set to false to check for ANY.  
| _Source:_[[Groups.scar
(833)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Boolean SGroup_GetMoraleInvulnerable( String groupname, Boolean all )  
---  
|  Check morale invulnerablity state for ALL or ANY squads in a squad group.
Set all param to true to check for ALL or set to false to check for ANY.  
| _Source:_[[Groups.scar
(864)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
String SGroup_GetName( SGroupID sgroup )  
---  
|  Returns the name of a given squad group.  
| _Source:_[[LuaGroup.cpp
(525)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Position SGroup_GetPosition( SGroupID group )  
---  
|  Returns the center position of a squad group.  Despawned squads are
ignored.  
| _Source:_[[LuaGroup.cpp
(500)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
SquadID SGroup_GetSpawnedSquadAt( SGroupID group, Integer index )  
---  
|  Returns the spawned squad at a certain position in the group.  This is a
one-based index (use index 1 to get the first squad in the group.) It is an
error if index > SGroup_CountSpawned().  
| _Source:_[[LuaGroup.cpp
(464)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Real SGroup_GetTotalHealthCurrent( String groupName )  
---  
|  Returns the sum of the current healths of all entities in all squads in the
group.  
| _Source:_[[WXPGroups.scar
(99)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPGroups.scar)  
  
Real SGroup_GetTotalHealthMax( String groupName )  
---  
|  Returns the sum of the maximum healths of all entities in all squads in the
group.  
| _Source:_[[WXPGroups.scar
(116)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPGroups.scar)  
  
Boolean SGroup_HasAnyReinforced( String sgroupname, String squadblueprint )  
---  
|  Returns true if the sgroup has ANY squads of type blueprint have received
reinforcements  
| _Source:_[[Groups.scar
(1076)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Boolean SGroup_HasLeader( String groupname, Boolean all )  
---  
|  Check if ALL or ANY squads in a sgroup have a leader  Set all param to true
to check for ALL or set to false to check for ANY.  
| _Source:_[[Groups.scar
(880)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Void SGroup_Intersection( SGroupID group, SGroupID grouptointersect )  
---  
|  Same as EGroup_Intersection. Note: You cannot mix squad groups and entity
groups.  
| _Source:_[[LuaGroup.cpp
(437)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Boolean SGroup_IsEmpty( String name )  
---  
|  Returns true if a named squad group is empty  
| _Source:_[[Groups.scar
(689)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Boolean SGroup_IsInCover( String sgroupname, Boolean all )  
---  
|  Returns true if ALL or ANY squads are in cover.  
| _Source:_[[Groups.scar
(620)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Boolean SGroup_IsInfiltrated( String sgroupname, Boolean all )  
---  
|  Returns true if ALL or ANY squads in a group are infiltrated  
| _Source:_[[Groups.scar
(669)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Boolean SGroup_IsInHold( String groupName, String buildingsGroupName, Boolean
all )  
---  
|  Returns true if all or any squads in the sgroup are in the hold of any of
the buildings in the buildings egroup  It is not required that all (or even
any) buildings in the buildings group have a hold  
| _Source:_[[WXPGroups.scar
(134)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPGroups.scar)  
  
Boolean SGroup_IsMoraleBroken( String groupname, Boolean all )  
---  
|  Returns true if ALL or ANY items in a group have broken morale  
| _Source:_[[Groups.scar
(709)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Boolean SGroup_IsOnScreen( String groupname )  
---  
|  Returns true if ANY entities in ANY squads of a group are on currently
screen  IMPORTANT: This function does not check the FOW. It will return true
even if the item is not revealed in FOW  
| _Source:_[[Groups.scar
(1032)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Boolean SGroup_IsSelected( String groupname )  
---  
|  Return true if all items in a group are selected  
| _Source:_[[Groups.scar
(1021)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Boolean SGroup_IsUnderAttack( String sgroupname, Boolean all )  
---  
|  Returns true if ALL or ANY squads are under attack.  
| _Source:_[[Groups.scar
(643)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Boolean SGroup_IsUnderAttackByPlayer( String sgroupname, Boolean all, PlayerID
player )  
---  
|  Returns true if ALL or ANY squads are under attack.  
| _Source:_[[Groups.scar
(631)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Void SGroup_Remove( SGroupID group, SquadID squadron )  
---  
|  Removes an squadron from a group.  
| _Source:_[[LuaGroup.cpp
(455)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaGroup.cpp)  
  
Void SGroup_ReSpawn( String groupname )  
---  
|  Respawn all despawned squads in a group.  
| _Source:_[[Groups.scar
(978)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Void SGroup_ReSpawnMarker( String!groupname!String markerName )  
---  
|  Respawns all squads in a group at a given position  
| _Source:_[[Groups.scar
(1014)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Void SGroup_ReSpawnMarkerWithEffect( String groupName, String markername,
string eventFilename )  
---  
|  Respawns the group at a location and triggers the event file at the
location of every entity belonging to every squad in the group  Example:
SGroup_ReSpawnWithEffect("my_group", "mymarker",
"data:Art/Events/Unit_Upgrade_Morale_FX/Reinforce_Trooper")  
| _Source:_[[WXPGroups.scar
(90)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPGroups.scar)  
  
Void SGroup_ReSpawnPosition( String!groupname!ScarPosition position )  
---  
|  Respawns all squads in a group at a given position  
| _Source:_[[Groups.scar
(1000)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Void SGroup_SelfDestroy( String sgroupname, Boolean spawnedOnly )  
---  
|  Takes the given sgroupname and issues the 'Destroy' command to all squads.
It should behave the same as if the player hit the delete key for each member.
To absolutely kill squads, this should be used instead of either
SGroup_SetAvgHealth(sgroupname, 0) or SGroup_DestroyAllSquads(sgroupname) as
both of these do not always accomplish the desired effect  
| _Source:_[[WXPScarUtil.scar
(237)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
Real SGroup_SetAvgHealth( String groupname, Real healthPercent )  
---  
|  Sets the health of each squad in a squad group to a given percent [0.0,
1.0].  
| _Source:_[[Groups.scar
(734)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Real SGroup_SetAvgMorale( String groupname, Real moralePercent )  
---  
|  Sets the moral of each squad in a squad group to a given percent [0.0,
1.0].  
| _Source:_[[Groups.scar
(776)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Void SGroup_SetHealthInvulnerable( String groupname, Boolean enabled )  
---  
|  Enable/Disable invulnerablity for an entire squad group.  IMPORTANT: You
must disable invulnerability for everytime you enable it!  
| _Source:_[[Groups.scar
(818)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Void SGroup_SetMoraleInvulnerable( String groupname, Boolean enabled )  
---  
|  Enable/Disable morale invulnerablity for an entire squad group.  IMPORTANT:
You must disable invulnerability for everytime you enable it!  
| _Source:_[[Groups.scar
(849)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Void SGroup_SetPlayerOwner( String groupname, PlayerID owner )  
---  
|  Changes the player owner of spawned and despawned squads in an SGroup.  
| _Source:_[[Groups.scar
(789)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Groups.scar)  
  
Boolean SGroup_WasAttacked( SGroupID victims, SGroupID attackers )  
---  
|  Returns true if any of the victims were attacked by any of the attackers in
the last one second.  
| _Source:_[[LuaSquad.cpp
(1145)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Boolean Squad_AddLeader( SquadID squad )  
---  
|  Add a leader to a squad. Returns true on success and false on error.  This
function will return false for squads that do no have reinforce extension.  
| _Source:_[[LuaSquad.cpp
(922)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Boolean Squad_AddLeaderAtIndex( SquadID squad, Integer index )  
---  
|  Add a leader to a squad using the given index in the squad's leader
extension info. Returns true on success and false on error.  This function
will return false for squads that do no have reinforce extension. Only values
from 1 to 4 are valid for the index.  
| _Source:_[[LuaSquad.cpp
(937)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Boolean Squad_CanSeeEntity( SquadID squad, EntityID entity )  
---  
|  Returns true if a given entity is in the squads sight radius and is NOT
infiltrated.  
| _Source:_[[LuaSquad.cpp
(702)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Boolean Squad_CanSeeSquad( SquadID squad, SquadID target )  
---  
|  Returns true if a target squad is in the squads sight radius and is NOT
infiltrated.  
| _Source:_[[LuaSquad.cpp
(720)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Boolean Squad_CanUpgradeWeapon( SquadID squad, String weaponname )  
---  
|  Returns true if this squadron can upgrade with given unit.  
| _Source:_[[LuaSquad.cpp
(481)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Integer Squad_Count( SquadID squad )  
---  
|  Returns the number of units currently in a squad (spawned AND despawned!!)  
| _Source:_[[LuaSquad.cpp
(88)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaSquad.cpp)  
  
Integer Squad_CountLeaders( SquadID squad )  
---  
|  Counts the number of leaders in the squad  
| _Source:_[[LuaSquad.cpp
(854)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
SquadID Squad_Create( String squadblueprint, PlayerID player, Position pos,
Integer loadoutCount )  
---  
|  Create a squad and assign it to a player.  This will create a squad of size
'loadoutCount' and of unit type 'trooper_base' (from squad blueprint)  
Note: if loadoutCount is zero, the min loadout will be used. loadoutCount will
be clipped to the max loadout if it ever exceeds it.  
| _Source:_[[LuaSquad.cpp
(137)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Boolean Squad_DeepStrikeToPos( SGroupID sgroup, String ebpname, Position pos )  
---  
|  Deep strike a group of DESPAWNED squads to a given location.  This function
will do nothing if the squad is in SquadStateLoad (loading a transport)  
  
ebpname is the name of the building with the deepstrike_ext (ie
space_marine_orbital_relay)  
  
you should never assume that this function will deepstrike your units because
there may not be enough room!  
| _Source:_[[LuaSquad.cpp
(1005)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Void Squad_DeSpawn( SquadID squad )  
---  
|  Despawn the entire squad at its current position.  
| _Source:_[[LuaSquad.cpp
(78)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaSquad.cpp)  
  
Void Squad_Destroy( SquadID squad )  
---  
|  Remove an squad from the world and destroy it.  
| _Source:_[[LuaSquad.cpp
(41)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaSquad.cpp)  
  
SquadID Squad_Detach( SquadID squad )  
---  
|  Detaches an attached squad and returns the new detached squad.  To call
this function the squad must have an attach extension and an attached squad.  
| _Source:_[[LuaSquad.cpp
(892)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Boolean Squad_Exists( Integer squadGameID )  
---  
|  Returns true if a squad with the given game id exists in the world  To get
equivalent functionality, put your squad into a squad group and check if that
squad group is empty.  
| _Source:_[[LuaSquad.cpp
(179)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaSquad.cpp)  
  
Void Squad_FacePosition( SquadID squad, Position pos )  
---  
|  Set the rotation of all troopers in a squad to face the position.  The
leader of the squad will face the position and all other troops will use the
same rotation as their leader.  
  
This function works on spawned squads only.  
| _Source:_[[LuaSimDynamics.cpp
(52)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaSimDynamics.cpp)  
  
Void Squad_FaceSquad( SquadID squad1, SquadID squad2 )  
---  
|  Get 2 squads to face each other.  The leaders of the squad will face each
other, and all troopers in the squad will use the same rotation as their
leader.  
  
This function works on spawned squads only.  
| _Source:_[[LuaSimDynamics.cpp
(78)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaSimDynamics.cpp)  
  
Void Squad_ForceResetWeapons( SquadID squad )  
---  
|  Forces all weapons on all hardpoints to default for all members of the
squad  
| _Source:_[[LuaSquad.cpp
(501)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Integer Squad_ForceUpgradeWeapons( SquadID squad, String weaponname, Integer
nUpgrades )  
---  
|  Force a given number of troops in a squad to upgrade their weapons
regardless of requirments.  Returns the number of troopers succesfully
upgraded. Pass in zero to upgrade all troops.  
| _Source:_[[LuaSquad.cpp
(532)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Integer Squad_GetActiveCommand( SquadID squad )  
---  
|  Returns the active squad command. Valid squad commands are
SQUADSTATEID_Idle, SQUADSTATEID_Move, SQUADSTATEID_Construction,
SQUADSTATEID_Capture, SQUADSTATEID_Combat, SQUADSTATEID_Melee,
SQUADSTATEID_CombatStance, SQUADSTATEID_Patrol  
| _Source:_[[LuaSquad.cpp
(608)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
String Squad_GetAttachedBlueprintName( SquadID squad )  
---  
|  Returns the name of the attached squad blueprint (from the attribute
editor)  
| _Source:_[[LuaSquad.cpp
(873)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
String Squad_GetBaseUnitName( SquadID squad )  
---  
|  Returns a string containing the base unit name for the current squadron  
| _Source:_[[LuaSquad.cpp
(226)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
String Squad_GetBlueprintName( SquadID squad )  
---  
|  Returns the name of the squad blueprint (from the attribute editor)  
| _Source:_[[LuaSquad.cpp
(129)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaSquad.cpp)  
  
Integer Squad_GetCoverType( SquadID squad, Integer trooperIndex )  
---  
|  Find out what type of cover a given trooper in a squad is in.  Trooper
index is in the range [0..n-1]  
Returns CT_None if trooper does not have cover extension Returns one of the
possible cover types: CT_None, CT_Light, CT_Heavy, CT_Negative, CT_Blocking,
CT_Stealth  
| _Source:_[[LuaSquad.cpp
(663)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
String Squad_GetFormation( SquadID squad )  
---  
|  Gets the name of the formation for the given squad  If the squad does not
have formation, it returns the default formation BLOCK  
| _Source:_[[LuaSquad.cpp
(957)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Integer Squad_GetGameID( SquadID squad )  
---  
|  Returns an integer containing the unqiue squad ID for this squad.  NOTE:
This function is for internal use only and shouldn't be called in Scar code.  
| _Source:_[[LuaSquad.cpp
(136)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaSquad.cpp)  
  
Real Squad_GetHealth( SquadID squad )  
---  
|  Returns the current health of a squad.  The current health of the squad is
the total health of each entity in that squad.  
| _Source:_[[LuaSquad.cpp
(289)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Boolean Squad_GetHealthInvulnerable( SquadID squad )  
---  
|  Returns true if any entities in a squad are invulnerable.  
| _Source:_[[LuaSquad.cpp
(771)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Real Squad_GetHealthMax( SquadID squad )  
---  
|  Returns the max health of the squad.  The max health of a squad is the max
health of each entity in that squad. This means that the max health of a squad
may change when entities are added or removed from the squad.  
  
  
| _Source:_[[LuaSquad.cpp
(381)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
String Squad_GetLeaderBP( SquadID squad )  
---  
|  Returns the entity blueprint name for the leader of a squad.  If a unit is
attached to the squad, this will always be the leader otherwise the sergeant,
then the a trooper.  
| _Source:_[[LuaSquad.cpp
(1239)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Integer Squad_GetMax( SquadID squad )  
---  
|  Returns the max number of units allowed in the squadron (from
squad_loadout_ext)  
| _Source:_[[LuaSquad.cpp
(278)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Integer Squad_GetMaxFromName( String squad_blueprint )  
---  
|  Returns the minimum number of units in the squadron (from
squad_loadout_ext)  
| _Source:_[[LuaSquad.cpp
(260)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Integer Squad_GetMin( SquadID squad )  
---  
|  Returns the minimum number of units in the squadron (from
squad_loadout_ext)  
| _Source:_[[LuaSquad.cpp
(232)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Integer Squad_GetMinFromName( String squad_blueprint )  
---  
|  Returns the minimum number of units in the squadron (from
squad_loadout_ext)  
| _Source:_[[LuaSquad.cpp
(242)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Real Squad_GetMorale( SquadID squad )  
---  
|  Returns the current morale of a squad as a percent [0.0, 1.0]  
| _Source:_[[LuaSquad.cpp
(331)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Boolean Squad_GetMoraleInvulnerable( SquadID squad )  
---  
|  Returns true if a squad is invulnerable to morale damage.  
| _Source:_[[LuaSquad.cpp
(812)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
PlayerID Squad_GetPlayerOwner( SquadID squad )  
---  
|  Returns the Player owner of the given squad. Squad MUST NOT be owned by the
world.  
| _Source:_[[LuaSquad.cpp
(95)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaSquad.cpp)  
  
Position Squad_GetPosition( SquadID squad )  
---  
|  Returns the average position of the spawned units in the squad. The
position is currently a lua table with three entries (x, y, z)  
| _Source:_[[LuaSquad.cpp
(50)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaSquad.cpp)  
  
Position Squad_GetPositionDeSpawned( SquadID squad )  
---  
|  Returns the average position of the despawned AND spawned units in the
squad.  
| _Source:_[[LuaSquad.cpp
(56)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaSquad.cpp)  
  
Real Squad_GetSpeed( SquadID squad )  
---  
|  Returns the movement speed of the LEADER in km per hour  
| _Source:_[[LuaSquad.cpp
(975)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Integer Squad_GetUpgradeMax( SquadID squad )  
---  
|  Returns the max number of upgrades this squadron can get (from
squad_loadout_ext)  
| _Source:_[[LuaSquad.cpp
(471)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Boolean Squad_GetWorldOwner( SquadID squad )  
---  
|  Returns true if the given squad is owned by the world  
| _Source:_[[LuaSquad.cpp
(160)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaSquad.cpp)  
  
Boolean Squad_HasArmourType( SquadID squad, String armourTypeName )  
---  
|  Checks if a squads base trooper blueprint has the given armour type.
armourTypeName param must be a valid armour type (type_armour) from the
Attribute Editor.  
  
| _Source:_[[LuaSquad.cpp
(827)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Boolean Squad_HasLeader( SquadID squad )  
---  
|  Returns true if a squad has been reinforced with a leader.  NOTE: Does not
check reinforce queue for queued leaders.  
| _Source:_[[LuaSquad.cpp
(848)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Boolean Squad_HasMorale( SquadID squad )  
---  
|  Returns whether or not the squad has morale.  
| _Source:_[[LuaSquad.cpp
(343)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Boolean Squad_IsAttached( SquadID squad )  
---  
|  Returns true if a squad has been attached.  
| _Source:_[[LuaSquad.cpp
(860)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Boolean Squad_IsInCover( SquadID squad, Boolean all )  
---  
|  Returns true if ALL or ANY troopers in a squad are in cover  
| _Source:_[[LuaSquad.cpp
(1157)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Boolean Squad_IsInfiltrated( SquadID squad )  
---  
|  Returns true if a squad has infiltrate enabled  This function will always
return false for squads that do not have a squad_infiltration_ext  
| _Source:_[[LuaSquad.cpp
(996)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Boolean Squad_IsInHold( SquadID squad, EGroupID buildingsGroup )  
---  
|  Returns true if the squad is in a hold of any building in the buildings
group  
| _Source:_[[LuaSquad.cpp
(1120)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Boolean Squad_IsMoraleBroken( SquadID squad )  
---  
|  Returns true if morale is broken for a squad  
| _Source:_[[LuaSquad.cpp
(1106)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Boolean Squad_IsReinforcing( SquadID squad )  
---  
|  Returns true if the squad is currently reinforcing. extdesc This function
will return false if the squad does not have a reinforce ext.  
| _Source:_[[LuaSquad.cpp
(623)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Boolean Squad_IsReinforcingLeader( SquadID squad )  
---  
|  Returns true if the squad is currentyly reinforcing a leader.  This
function will return false if the squad does not have a reinforce extension.  
| _Source:_[[LuaSquad.cpp
(630)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Boolean Squad_IsUnderAttack( SquadID squad )  
---  
|  Returns true if any trooper in the squad was attacked in the last second.  
| _Source:_[[LuaSquad.cpp
(696)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Boolean Squad_IsUnderAttackByPlayer( SquadID squad, PlayerID player )  
---  
|  Returns true if any trooper in the squad was attacked by the given player
in the last second  
| _Source:_[[LuaSquad.cpp
(690)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Boolean Squad_IsUpgrading( SquadID squad )  
---  
|  Returns true if the squad is currently upgrading. This function will return
false if the squad does not have a reinforce ext.  
| _Source:_[[LuaSquad.cpp
(636)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Void Squad_KillEntityWithBP( SquadID squad, String entitybp )  
---  
|  Go through the squad and destroy all entities with matching blueprints  
| _Source:_[[LuaSquad.cpp
(1269)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Void Squad_SetHealth( SquadID squad, Real healthPercent )  
---  
|  Set the health of all troopers in a squad. Health must be in range [0.0,
1.0]  
| _Source:_[[LuaSquad.cpp
(309)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Void Squad_SetHealthInvulnerable( SquadID squad, Boolean enabled )  
---  
|  Make a squad invulnerable to physical damage.  IMPORTANT: You must disable
invulnerability for everytime you enable it!  
| _Source:_[[LuaSquad.cpp
(744)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Void Squad_SetMorale( SquadID squad, Real moralePercent )  
---  
|  Set the morale of all troopers in a squad. Morale must be in range [0.0,
1.0]  
| _Source:_[[LuaSquad.cpp
(355)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Void Squad_SetMoraleInvulnerable( SquadID squad, Boolean enabled )  
---  
|  Makes a squad invulnerable to morale damage.  IMPORTANT: You must disable
morale invulnerability for everytime you enable it!  
| _Source:_[[LuaSquad.cpp
(793)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Void Squad_SetPlayerOwner( SquadID squad, PlayerID owner )  
---  
|  Changes the owner of the given squad.  
| _Source:_[[LuaSquad.cpp
(111)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaSquad.cpp)  
  
Void Squad_SetWorldOwner( SquadID squad )  
---  
|  Sets the owner to the world for all entities in the squad.  
| _Source:_[[LuaSquad.cpp
(166)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaSquad.cpp)  
  
Void Squad_Spawn( SquadID squad, Position pos )  
---  
|  Spawn the entire squad at a given position  
| _Source:_[[LuaSquad.cpp
(1185)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Void Squad_TurnOffVehiclePhysics( SquadID squad )  
---  
|  Turns off the rendering system for moving the squad around to make movement
seem more appropriate for a vehicle.  Turns off the rendering system for
moving the squad around to make movement seem more appropriate for a vehicle.  
| _Source:_[[LuaSquad.cpp
(1306)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Boolean Squad_UpgradeWeapon( SquadID squad, String weaponname )  
---  
|  Find a upgradable trooper in a squad and upgrade its weapon. Can only
upgrade to weapons which have all requirements met.  Use
Squad_ForceUpgradeWeapons to force all troops in a squad to upgrade their
weapons regardless of requirments.  
| _Source:_[[LuaSquad.cpp
(575)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
Integer Squad_WeaponCount( SquadID squad, String weaponname )  
---  
|  Returns the current number of weapons in a squad.  
| _Source:_[[LuaSquad.cpp
(488)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaSquad.cpp)  
  
**Stats**  
---  
**Functions**  
  
Real Stats_ActiveArmyCost( PlayerID playerID, Integer resourceType )  
---  
|  Amount of resources spent by player to acquire their army. Possible
resource types are RT_Requisition, RT_Power and RT_Pop.  
| _Source:_[[LuaStatLogging.cpp
(50)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaStatLogging.cpp)  
  
Integer Stats_PlayerResGathered( Integer playerID, Integer resourceType )  
---  
|  Amount of resources of the given type that the player with the given ID has
gathered. Possible resource types are RT_Requisition, RT_Power and RT_Pop.  
| _Source:_[[LuaStatLogging.cpp
(77)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaStatLogging.cpp)  
  
Integer Stats_PlayerResScore( Integer playerID, Integer resourceType )  
---  
|  Resource score gained by the specified player. Possible resource types are
RT_Requisition, RT_Power and RT_Pop.  
| _Source:_[[LuaStatLogging.cpp
(107)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaStatLogging.cpp)  
  
Integer Stats_PlayerResSpent( Integer playerID, Integer resourceType )  
---  
|  Amount of resources of the given type that the player with the given ID has
spent. Possible resource types are RT_Requisition, RT_Power and RT_Pop.  
| _Source:_[[LuaStatLogging.cpp
(87)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaStatLogging.cpp)  
  
Integer Stats_PlayerResTributed( Integer playerID, Integer resourceType )  
---  
|  Amount of resources of the given type that the player with the given ID has
tributed. Possible resource types are RT_Requisition, RT_Power and RT_Pop.  
| _Source:_[[LuaStatLogging.cpp
(97)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaStatLogging.cpp)  
  
Integer Stats_PlayerStructuresLost( Integer playerID )  
---  
|  Number of structures the player with the given ID has lost  
| _Source:_[[StatLogging.cpp
(460)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Stats/StatLogging.cpp)  
  
Integer Stats_PlayerStructuresRazed( Integer playerID )  
---  
|  Number of structures the player with the given ID has razed  
| _Source:_[[StatLogging.cpp
(444)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Stats/StatLogging.cpp)  
  
Integer Stats_PlayerUnitsKilled( Integer playerID )  
---  
|  Number of units the player with the given ID has killed  
| _Source:_[[StatLogging.cpp
(412)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Stats/StatLogging.cpp)  
  
Integer Stats_PlayerUnitsLost( Integer playerID )  
---  
|  Number of units the player with the given ID has lost  
| _Source:_[[StatLogging.cpp
(428)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Stats/StatLogging.cpp)  
  
Boolean Stats_PlayerWon( Integer playerID )  
---  
|  True if player has won.  
| _Source:_[[LuaStatLogging.cpp
(70)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaStatLogging.cpp)  
  
**Timer**  
---  
**Functions**  
  
Void Timer_Add( Integer timerId, Real period )  
---  
|  Add the amount of time to the specified timer  
| _Source:_[[Timer.scar
(28)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Timer.scar)  
  
Void Timer_Display( Integer timerId )  
---  
|  Display (in the console) the amount of time remaining in the specified
timer.  
| _Source:_[[Timer.scar
(87)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Timer.scar)  
  
Void Timer_End( Integer timerId )  
---  
|  Stop the specified timer.  
| _Source:_[[Timer.scar
(101)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Timer.scar)  
  
Void Timer_GetRemaining( Integer timerId )  
---  
|  Get the remaining time for the specified timer.  
| _Source:_[[Timer.scar
(58)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Timer.scar)  
  
Void Timer_Pause( Integer timerId )  
---  
|  Pause the specified timer.  
| _Source:_[[Timer.scar
(41)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Timer.scar)  
  
Void Timer_Resume( Integer timerId )  
---  
|  Resume the specified timer.  
| _Source:_[[Timer.scar
(74)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Timer.scar)  
  
Void Timer_Start( Integer timerId, Real period )  
---  
|  Start a timer with the specified id, taking the required period ( in
seconds )  
| _Source:_[[Timer.scar
(18)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Timer.scar)  
  
**UI**  
---  
**Functions**  
  
ButtonID Button_Add( String widgetName, Boolean visible, Boolean enabled,
Boolean modal )  
---  
|  Creates a SCAR button  The button will be represented by the widget with
the passed in name and visible/hidden and enabled/diabled based on the passed
in flags. This function will fail if a scar button associated with the passed
in widget already exists.  
| _Source:_[[LuaUI.cpp
(600)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
ButtonID Button_AddAbility( Boolean visible, Boolean enabled, Boolean modal )  
---  
|  Creates a SCAR ability button  The button will be visible/hidden and
enabled/disabled based on the passed in flags  
| _Source:_[[LuaUI.cpp
(617)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Boolean Button_Exists( ButtonID buttonID )  
---  
|  Checks whether the identified SCAR button currently exists  Will fail if
the identified button does not exist  
| _Source:_[[LuaUI.cpp
(641)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Boolean Button_GetEnabled( ButtonID buttonID )  
---  
|  Checks whether the identified SCAR button is currently enabled  Will fail
if the identified button does not exist  
| _Source:_[[LuaUI.cpp
(688)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Boolean Button_GetPressed( ButtonID buttonID )  
---  
|  Checks whether the identified SCAR button has been pressed  Will fail if
the identified button does not exist  
| _Source:_[[LuaUI.cpp
(708)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Boolean Button_GetPressedEntity( ButtonID buttonID, EGroupID egroup )  
---  
|  Adds the entity that was clicked to the passed in EGroup  Will return true
if an entity was clicked on and false otherwise. Will fail if the identified
button does not exist, if the button wasn't pressed, or if the button isn't
modal.  
| _Source:_[[LuaUI.cpp
(745)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Position Button_GetPressedPosition( ButtonID buttonID )  
---  
|  Return the position that was clicked  Will fail if the identified button
does not exist, if the button wasn't pressed, or if the button isn't modal  
| _Source:_[[LuaUI.cpp
(728)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Boolean Button_GetPressedSquad( ButtonID buttonID, SGroupID sgroup )  
---  
|  Adds the squad that was clicked to the passed in SGroup  Will return true
if a squad was clicked on and false otherwise. Will fail if the identified
button does not exist, if the button wasn't pressed, or if the button isn't
modal  
| _Source:_[[LuaUI.cpp
(773)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Boolean Button_GetVisible( ButtonID buttonID )  
---  
|  Checks whether the identified SCAR button is currently visible  Will fail
if the identified button does not exist  
| _Source:_[[LuaUI.cpp
(668)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Void Button_Remove( ButtonID buttonID )  
---  
|  Removes the identified SCAR button  Will fail if the identified button does
not exist  
| _Source:_[[LuaUI.cpp
(627)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Void Button_SetEnabled( ButtonID buttonID, Boolean enable )  
---  
|  Enables or disables the identified SCAR button  Will fail if the identified
button does not exist  
| _Source:_[[LuaUI.cpp
(698)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Void Button_SetIndexHint( ButtonID buttonID, Integer hint )  
---  
|  Allows the button owner to express a user interface location preference.
The user interface may not follow this request - for example the prefered
location may be taken.  
| _Source:_[[LuaUI.cpp
(719)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Void Button_SetModalInstruction( ButtonID buttonID, LocString instruction )  
---  
|  Sets the tooltip title and description for the identified button  Will fail
if the identified button does not exist  
| _Source:_[[LuaUI.cpp
(876)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Void Button_SetTextures( ButtonID buttonID, String enabled, String disabled,
String hover )  
---  
|  Sets the enabled, disabled and hover textures for the identified SCAR
button  Will fail if the identified button does not exist  
| _Source:_[[LuaUI.cpp
(801)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Void Button_SetTexturesFromSquadBlueprint( ButtonID buttonID, String
squadblueprint )  
---  
|  Sets all for the identified SCAR button from the icon of the specified
squad blueprint  Will fail if the identified button does not exist  
| _Source:_[[LuaUI.cpp
(812)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Void Button_SetTooltip( ButtonID buttonID, LocString title, LocString
description )  
---  
|  Sets the tooltip title and description for the identified button  Will fail
if the identified button does not exist  
| _Source:_[[LuaUI.cpp
(838)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Void Button_SetTooltipFromSquadBlueprint( ButtonID buttonID, String
squadblueprint )  
---  
|  Sets the tooltip title and description for the identified button from the
squadblueprint  Will fail if the identified button does not exist  
| _Source:_[[LuaUI.cpp
(851)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Void Button_SetVisible( ButtonID buttonID, Boolean visible )  
---  
|  Hides or shows the identified SCAR button  Will fail if the identified
button does not exist  
| _Source:_[[LuaUI.cpp
(678)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Void EventCue_DoEvent( String icon, String sound, LocString title, LocString
desc )  
---  
|  Spawn a custom event cue item from the
data:art/ui/ingame/event_cue_icons/custom/ folder and the data:sound/ folder
ie. EventCue_DoEvent( 'icon_image', 'icon_sound', '$20400', 'You can also just
use text if you dont care for localization' )  
| _Source:_[[LuaUI.cpp
(464)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Void EventCue_Enable( Boolean enabled )  
---  
|  Toggles event cue ui and all vocalizations (selection, ordering, game
events...)  
| _Source:_[[LuaUI.cpp
(138)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Void Flash_ConstructionButton( String ebpname, Boolean enable, Boolean
stopFlashingWhenClicked )  
---  
|  Enable/Disable flashing on construction buttons for builder units.  Pass in
the ebp name for the building button you want to flash  
| _Source:_[[LuaUI.cpp
(329)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Void Flash_OtherButton( String bindingname, Integer bindingparam, Boolean
enable, Boolean stopFlashingWhenClicked )  
---  
|  Flash other binding. See extended description in scardoc.  bindingname,
bindingparams  
move_modal, not 0 - used  
attackmove_modal, 0 - not used  
attackground_modal, 0 - not used  
jump_modal, 0 - not used  
rampage_modal, 0 - not used  
unload_modal, 0 - not used  
attach_modal, 0 - not used  
player_resource, 0 - power resource, 1 - requistion resource, 2 - ork resource  
focus_on_next, 0 - next builder button, 1 - next military button, 2 - next
research button  
dlg_objectives, 0 - not used  
build_structures_menu, 0 - not used  
command_infiltrate, 0 - not used  
command_possess, 0 - not used  
  
| _Source:_[[LuaUI.cpp
(451)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Void Flash_ProductionButton( Integer itemtype, String itemname, Boolean
enable, Boolean stopFlashingWhenClicked )  
---  
|  Enable/Disable flash production buttons itemtype PQ_Research, PQ_Squad, or
PQ_AddOn  PQ_Research - itemname is the name of the research blueprint  
PQ_AddOn - itemname is the name of the addon blueprint  
PQ_Squad - itemname is the name of the squad blueprint  
  
| _Source:_[[LuaUI.cpp
(349)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Void Flash_ReinforcementButton( Integer itemtype, String squadbpname, String
weaponname, Boolean enable, Boolean stopFlashingWhenClicked )  
---  
|  Enable/Disable flashing of reinforcement buttons itemtype RT_Trooper,
RT_Leader, RT_WeaponUpgrade  weaponname is only used when itemtype is
RT_WeaponUpgrade  
| _Source:_[[LuaUI.cpp
(386)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
LocString Hotkey_GetText( String hotkeyname )  
---  
|  Returns the display text for a hotkey from the hotkeys file  
| _Source:_[[LuaUI.cpp
(314)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Void Objective_Add( LuaTable obj_table, Boolean is_primary_obj )  
---  
|  Add a new objective using an objective table.  Example obj_table:  
obj_table = { title_id = 400009, short_desc_id = 400010, help_tip_id = 400011
}  
| _Source:_[[UI.scar
(12)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/UI.scar)  
  
Boolean Objective_Exists( Integer title_id )  
---  
|  Returns true if an objective exists  
| _Source:_[[LuaUI.cpp
(150)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Integer Objective_GetState( Integer title_id )  
---  
|  Returns OS_Incomplete, OS_Complete or OS_Failed  
| _Source:_[[LuaUI.cpp
(240)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Void Objective_PingRemove( Integer title_id, Integer ping_id )  
---  
|  Removes the identified ping from the identified objective  
| _Source:_[[LuaUI.cpp
(272)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Void Objective_ResetPlayerColor( PlayerID player )  
---  
|  Resets a player's objectives colors to the defaults  
| _Source:_[[LuaUI.cpp
(296)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Void Objective_SetPlayerColor( PlayerID player, MathPrim::Colour normal,
MathPrim::Colour failed )  
---  
|  Sets a player's objectives colors  
| _Source:_[[LuaUI.cpp
(287)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Void Objective_SetState( Integer title_id, Integer state )  
---  
|  Set an objective to OS_Complete or OS_Failed  You cannot set an objectives
state to OS_Incomplete. When an objective is completed or failed, it will
trigger a ui event icon.  
| _Source:_[[LuaUI.cpp
(214)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Void Objective_ShowScreen( Void )  
---  
|  Opens up the objectives menu for the player  
| _Source:_[[LuaUI.cpp
(144)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
PingID Ping_Marker( String markername, Boolean is_looping, String ping_type )  
---  
|  Scar ping at a marker position. use ping_type 'attack' for attack pings
otherwise default ping will be used  
| _Source:_[[UI.scar
(73)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/UI.scar)  
  
PingID Ping_Position( ScarPosition pos, Boolean is_looping, String ping_type )  
---  
|  Scar ping at a position. Scar ping will show up on terrain and minimap. use
ping_type 'attack' for attack pings otherwise default ping will be used  
| _Source:_[[UI.scar
(44)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/UI.scar)  
  
Void Ping_Stop( PingID pingID )  
---  
|  Use this to stop a looping ping  
| _Source:_[[UI.scar
(25)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/UI.scar)  
  
Void Taskbar_EnableStrategicUI( String strat_ebp_name, Boolean enable )  
---  
|  Enable strategic point, relic, or objective ui  
| _Source:_[[LuaUI.cpp
(479)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Integer Taskbar_GetHelpTextLevel( Void )  
---  
|  Returns HTL_None, HTL_Min, or HTL_Max  
| _Source:_[[LuaUI.cpp
(569)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Boolean Taskbar_HasFocusedOnHQ( Real secs )  
---  
|  Returns true if the HQ has been focused on using the Home key in the last
amount of time  
| _Source:_[[LuaUI.cpp
(562)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Void Taskbar_HideStrategicUITimer( String strat_ebp_name )  
---  
|  Clear the time and hide ui  
| _Source:_[[LuaUI.cpp
(519)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Boolean Taskbar_IsMinimized( Void )  
---  
|  Returns true if the taskbar is minimized and false if it is in its normal
state  
| _Source:_[[LuaUI.cpp
(539)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Void Taskbar_SetHelpTextLevel( Integer level )  
---  
|  Set tooltip level to HTL_None, HTL_Min, or HTL_Max  
| _Source:_[[LuaUI.cpp
(575)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Void Taskbar_SetStrategicUITimer( String strat_ebp_name, PlayerID player,
Integer secsRemaining )  
---  
|  Set the timer beside a strategic UI  
| _Source:_[[LuaUI.cpp
(499)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Void Taskbar_ShowMenu( Boolean show )  
---  
|  Activate scar submenu on the taskbar  
| _Source:_[[LuaUI.cpp
(581)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Void UI_HideCount( String counterName )  
---  
|  Hide and remove a counter  
| _Source:_[[WXPScarUtil.scar
(399)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
Void UI_HideCountdown( )  
---  
|  Prematurely hide/remove a countdown  
| _Source:_[[UI.scar
(119)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/UI.scar)  
  
Void UI_HideRatio( String ratioName )  
---  
|  Hide and remove a ratio  
| _Source:_[[WXPScarUtil.scar
(440)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
Void UI_ShowCount( String counterName, PlayerID player, Integer formatID, Real
initialValue )  
---  
|  Create a counter with a displayed value. Assign a player and the formatID
(aka. Localized String value )  Example: UI_ShowCount( "ct_test", g_Player1,
861016, 5 )  
| _Source:_[[WXPScarUtil.scar
(347)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
Void UI_ShowCountdown( Integer formatID, Real secsRemaining )  
---  
|  Start a countdown displaying secsRemaining. Timer will automagically
countdown and hide once done.  Pass in a formatID with format 'Timer title:
%1TIME%'  
| _Source:_[[UI.scar
(98)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/UI.scar)  
  
Void UI_ShowCountDXP( String counterName, PlayerID player, Integer formatID,
Real initialValue )  
---  
|  Create a counter with a displayed value. Assign a player and the formatID
(aka. Localized String value )  Example: UI_ShowCount( "ct_test", g_Player1,
861016, 5 )  
| _Source:_[[WXPScarUtil.scar
(379)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
Void UI_ShowCountUpdate( String counterName, Real countValue )  
---  
|  Update the value of a counter. Pass in the name and the new value for the
counter to display  
| _Source:_[[WXPScarUtil.scar
(335)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
Void UI_ShowCountUpdateDxp( String counterName, Real countValue, Integer
formatID. )  
---  
|  Update the value of a counter. Pass in the name the new value for the
counter to display and the formatID  
| _Source:_[[WXPScarUtil.scar
(368)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
Void UI_ShowRatio( String counterName, PlayerID player, Integer formatID, Real
value1, Real value2 )  
---  
|  Create a ratio with displayed values. Assign a player and the formatID
(aka. Localized String value )  Example: UI_ShowRatioDxp( "ratio_test",
g_Player1, 38025, 4, 5 )  
| _Source:_[[WXPScarUtil.scar
(411)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
Void UI_ShowRatioUpdate( String ratioName, Integer formatID, Real value1, Real
value2 )  
---  
|  Update the values of a ratio. Pass in the name, the formatID (aka.
Localized String value) and the new values for the ratio to display  
| _Source:_[[WXPScarUtil.scar
(428)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
Void UIWarning_Show( LocString locText )  
---  
|  Displays a breif UI warning in the critical alert message area.  PLEASE be
very careful how you use this as it can cause localization issues. For
example, if you want to display the message 'PlayerName1 is going to win!',
you CANNOT use concatanation in lua to create the string, you should use
Loc_FormatText instead. Ask for help if you are unsure.  
| _Source:_[[LuaUI.cpp
(124)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Void WinWarning_Add( String name, PlayerID player, String icon, LocString
wWinConditionName, LocString wHelpTip )  
---  
|  Create win/lose warning. You can use the name to reference the warning
later.  String name - The name of the win warning. Each win warning needs a
unique name so you have a way of changing its text at a later time.  
PlayerID player - The player that this win warning applies to. This isnt used
right now, but its good to have in case we want to make the text the same
color as the player or something.  
String icon - The name of the icon. Again, this is not used right now, but it
may be in the future.  
LocString wWinConditionName - This is a localized string containing the name
of the win condition that this win warning applies to. This text is used for
the title of the win warnings help tip.  
LocString wHelpTip - This is a localized string containing the help tip
description.  
  
| _Source:_[[LuaUI.cpp
(74)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Boolean WinWarning_Exists( String name )  
---  
|  Returns true if the named win warning exists.  
| _Source:_[[LuaUI.cpp
(102)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Void WinWarning_Remove( String name )  
---  
|  Removes an added win/lose warning  
| _Source:_[[LuaUI.cpp
(93)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
Void WinWarning_SetText( String name, LocString locText )  
---  
|  Set the text for a win warning.  Designers: PLEASE be careful how you use
this. Use Loc_FormatText where nesc. for localization.  
| _Source:_[[LuaUI.cpp
(112)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaUI.cpp)  
  
**Util**  
---  
**Functions**  
  
Void Misc_BreakCurrentlySelectedSquad( )  
---  
|  Breaks the morale of the currently selected squad  
| _Source:_[[ScarUtil.scar
(658)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
Void Misc_DetectAnyInput( )  
---  
|  Checks if any input event have occured in the last second  
| _Source:_[[ScarUtil.scar
(651)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
Void SetCommanderPowerSword( PlayerID playerId )  
---  
|  Set the Force Commanders weapon to be Power Sword  This function should be
used in any mission where the Force Commander shouldnt have a Daemon hamemr.  
| _Source:_[[ScarUtil.scar
(603)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
Void SetInquisitorPowerSword( PlayerID playerId )  
---  
|  Set the Inquisitors weapon to be Power Sword  This function should be used
in any mission where the Toth (Inquisitor) shouldnt have a Daemon hamemr.  
| _Source:_[[ScarUtil.scar
(633)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
ButtonID Util_AbilityButton_Create( LuaConfig::RefTable textureTable,
LuaConfig::RefTable tooltipTable, Boolean enabled )  
---  
|  Create and Ability Button  Must pass in a table of tga file references and
localized string numbers.  
Example:  
local table1 = {"command_icons/stance_burn", "command_icons/stance_hold",
"command_icons/stance_cease"}  
"command_icons/stance_burn" = enabled icon, "command_icons/stance_hold" =
disabled icon, "command_icons/stance_cease" = mouseover icon  
local table2 = { "$830050", "$830051"}  
"$830050" = title, "$830051" = description  
  
g_buttonID1 = Util_SGroupAbilityButton_Create(table1, table2, false)  
  
| _Source:_[[WXPButton.scar
(18)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPButton.scar)  
  
ButtonID Util_AbilityButton_CreateModal( LuaConfig::RefTable tooltipTable,
Boolean enabled )  
---  
|  Create and Modal Ability Button  Must pass in a table of tga file
references and localized string numbers.  
Example:  
local table1 = {"command_icons/stance_burn", "command_icons/stance_hold",
"command_icons/stance_cease"}  
"command_icons/stance_burn" = enabled icon, "command_icons/stance_hold" =
disabled icon, "command_icons/stance_cease" = mouseover icon  
local table2 = { "$830050", "$830051"}  
"$830050" = title, "$830051" = description  
  
g_buttonID1 = Util_SGroupAbilityButton_Create(table1, table2, false)  
  
| _Source:_[[WXPButton.scar
(39)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPButton.scar)  
  
Void Util_AttackGroundMarkerRandomRadius( String sgroupname, String markername
)  
---  
|  Gets units to attack the ground at a random position within the radius of a
marker  Use this function to create controlled random ground attacks to make
units appear more lifelike  
| _Source:_[[WXPScarUtil.scar
(704)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
Void Util_AttackMoveMarkerRandomRadius( String sgroupname, String markername )  
---  
|  Gets units moving to a random position within the radius of a marker  Use
this function to create controlled random movement to make units appear more
lifelike  
| _Source:_[[WXPScarUtil.scar
(682)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
Void Util_Autosave( String localizedID )  
---  
|  Creates an Autosave and prints text to screen to let player know its
happening.  Use this function to create a save game in the single player game  
| _Source:_[[ScarUtil.scar
(783)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
Util_ButtonManagerUpdateAll( Void )  
---  
|  Forces an update of all buttons in both the SGroup and EGroup button
visibility managers  Calling this function should not be needed in most cases,
and should be avoided because of performance overheads.  
| _Source:_[[WXPButton.scar
(89)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPButton.scar)  
  
Boolean Util_CheckOneTeamLeft( String win_condition )  
---  
|  If only one team is alive, players on that team win. Returns true if one
team left.  
| _Source:_[[ScarUtil.scar
(301)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
beaconID Util_CreateBeaconMarker_Blue( String markerName )  
---  
|  Create an Objective Beacon FX at a marker  
| _Source:_[[WXPScarUtil.scar
(487)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
beaconID Util_CreateBeaconMarker_Red( String markerName )  
---  
|  Create an Objective Beacon FX at a marker  
| _Source:_[[WXPScarUtil.scar
(473)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
beaconID Util_CreateBeaconPosition_Blue( ScarPos position )  
---  
|  Create an Objective Beacon FX at a position  
| _Source:_[[WXPScarUtil.scar
(480)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
beaconID Util_CreateBeaconPosition_Red( ScarPos position )  
---  
|  Create an Objective Beacon FX at a position  
| _Source:_[[WXPScarUtil.scar
(466)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
SGroupID Util_CreateHorrorsAndSummon( PlayerID playerId, String
squadgroupName, Position pos, Integer numsquads, Integer loadout )  
---  
|  Creates horrors and summons them in  Use loadout of zero to create a squad
at its min loadout. Squads can never exceed their max loadout.  
| _Source:_[[ScarUtil.scar
(282)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
SGroupID Util_CreateSquadsAndDropPodIn( PlayerID playerId, String
squadgroupName, String squadBlueprint, Position pos, Integer numsquads,
Integer loadout )  
---  
|  Creates a given number of squads with a loadout at a position and adds them
to a squadgroup. The squads are then dropped in a droppod.  Use loadout of
zero to create a squad at its min loadout. Squads can never exceed their max
loadout.  
| _Source:_[[ScarUtil.scar
(262)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
SGroupID Util_CreateSquadsAtMarker( PlayerID playerId, String squadgroupName,
String squadBlueprint, String markername, Integer numsquads )  
---  
|  Creates a given number of squads at a marker position and adds them to a
squadgroup. The squadgroup will be created if it doesnt exist.  Squads will be
created with min loadout.  
| _Source:_[[ScarUtil.scar
(247)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
SGroupID Util_CreateSquadsAtMarkerEx( PlayerID playerId, String
squadgroupName, String squadBlueprint, String markername, Integer numsquads,
Integer loadout )  
---  
|  Creates a given number of squads at a marker position with a loadout and
adds them to a squadgroup. The squadgroup will be created if it doesnt exist.
Use loadout of zero to create a squad at its min loadout. Squads can never
exceed their max loadout.  
| _Source:_[[ScarUtil.scar
(217)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
SGroupID Util_CreateSquadsAtMarkerRandom( PlayerID playerId, String
squadgroupName, String squadBlueprint, String markername, Integer numsquads )  
---  
|  Creates a given number of squads at a marker position and adds them to a
squadgroup. The squad will spawn at a slightly random position in relation to
the specified position. The squadgroup will be created if it doesnt exist.
Squads will be created with min loadout.  
| _Source:_[[ScarUtil.scar
(184)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
SGroupID Util_CreateSquadsAtMarkerRandomEx( PlayerID playerId, String
squadgroupName, String squadBlueprint, String markername, Integer numsquads,
Integer loadout )  
---  
|  Creates a given number of squads at a marker position with a loadout and
adds them to a squadgroup. The squad will spawn at a slightly random position
in relation to the specified position. The squadgroup will be created if it
doesnt exist.  Use loadout of zero to create a squad at its min loadout.
Squads can never exceed their max loadout.  
| _Source:_[[ScarUtil.scar
(154)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
SGroupID Util_CreateSquadsAtPosition( PlayerID playerId, String
squadgroupName, String squadBlueprint, Position pos, Integer numsquads )  
---  
|  Creates a given number of squads at a position and adds them to a
squadgroup. The squadgroup will be created if it doesnt exist.  Squads will be
created with min loadout.  
| _Source:_[[ScarUtil.scar
(232)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
SGroupID Util_CreateSquadsAtPositionEx( PlayerID playerId, String
squadgroupName, String squadBlueprint, Position pos, Integer numsquads,
Integer loadout )  
---  
|  Creates a given number of squads with a loadout at a position and adds them
to a squadgroup. The squadgroup will be created if it doesnt exist.  Use
loadout of zero to create a squad at its min loadout. Squads can never exceed
their max loadout.  
| _Source:_[[ScarUtil.scar
(199)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
SGroupID Util_CreateSquadsAtPositionRandom( PlayerID playerId, String
squadgroupName, String squadBlueprint, Position pos, Integer numsquads )  
---  
|  Creates a given number of squads at a position and adds them to a
squadgroup. The squad will spawn at a slightly random position in relation to
the specified position. The squadgroup will be created if it doesnt exist.
Squads will be created with min loadout.  
| _Source:_[[ScarUtil.scar
(169)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
SGroupID Util_CreateSquadsAtPositionRandomEx( PlayerID playerId, String
squadgroupName, String squadBlueprint, Position pos, Integer numsquads,
Integer loadout )  
---  
|  Creates a given number of squads with a loadout at a position and adds them
to a squadgroup. The squad will spawn at a slightly random position in
relation to the specified position. The squadgroup will be created if it
doesnt exist.  Use loadout of zero to create a squad at its min loadout.
Squads can never exceed their max loadout.  
| _Source:_[[ScarUtil.scar
(136)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
Void Util_DropPod( String sgroupname, ScarPosition pos )  
---  
|  Drop-pod an existing squadgroup to a position on the map  Works on spawned
or depspawned group  
| _Source:_[[ScarUtil.scar
(668)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
Void Util_DropPodMarker( String sgroupname, String markername )  
---  
|  Drop-pod an existing squadgroup to a marker on the map  Works on spawned or
depspawned group  
| _Source:_[[ScarUtil.scar
(681)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
Void Util_EGroupAbilityButton_Add2Manager( ButtonID button, String egroupname
)  
---  
|  Add an Ability Button that you want on an EGROUP to the Visibility Manager
The function Util_EGroupAbilityButton_ManageVisible() must be added after this
function is called for anything to happen.  
| _Source:_[[WXPButton.scar
(111)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPButton.scar)  
  
Void Util_EGroupAbilityButton_Remove( ButtonID button )  
---  
|  Remove an Ability Button from the EGroup Visibility Manager  This will
remove the button from the manager and hide it if it is visible.  
| _Source:_[[WXPButton.scar
(128)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPButton.scar)  
  
Void Util_GetEntitiesByBP( String sourcegroup, String destgroup, String bpname
)  
---  
|  Find all the entities with a given blueprint in sourcegroup and add them to
destgroup.  destgroup will be created if it does not already exist.  
| _Source:_[[ScarUtil.scar
(549)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
Void Util_GetSquadsByArmourType( String sourcegroup, String destgroup, String
armourtype )  
---  
|  Find all the squads with a given armour type in sourcegroup and add them to
destgroup.  destgroup will be created if it does not already exist. See
Squad_HasArmourType for list of valid armour types.  
| _Source:_[[ScarUtil.scar
(493)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
Void Util_GetSquadsByBP( String sourcegroup, String destgroup, String bpname )  
---  
|  Find all the squads with a given blueprint in sourcegroup and add them to
destgroup.  destgroup will be created if it does not already exist.  
| _Source:_[[ScarUtil.scar
(536)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
Number Util_GetTrailingNumber( String val )  
---  
|  Returns trailing numbers from a string, if it exists, nil otherwise. E.G.
"marker23" would return 23.  
| _Source:_[[ScarUtil.scar
(561)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
BlueprintTable Util_MakeBlueprintTable( Args args )  
---  
|  Function takes multiple strings and returns a BlueprintTable ( used for
SGroup_ContainsBlueprints )  Example:  
local bpTable = Util_MakeBlueprintTable( "chaos_marine_squad",
"chaos_marine_squad", "chaos_squad_bloodthirster" )  
\--Check if SGroup contains ALL items from the list (two chaos marines and a
bloodthirster)  
local result = SGroup_ContainsBlueprints( "sg_MyGroup", bpTable, true )  
  
\--Check if an SGroup contains ANY blueprints from the list result =
SGroup_ContainsBlueprints( "sg_MyGroup", bpTable, false )  
  
If the first parameter is a table, it will append entries to the existing
table  
| _Source:_[[ScarUtil.scar
(449)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
void Util_MarkerFX( String markername, String eventfile )  
---  
|  Play an events file at a given markers location  You need to specify the
path for the eventfile (e.g.
"data:Art/Events/Guard/Abilities/Strafe_ordered_target")  
| _Source:_[[ScarUtil.scar
(576)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
Void Util_MissionTitle( LocString loc_str )  
---  
|  Play the mission title fade.  
| _Source:_[[ScarUtil.scar
(702)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
Void Util_MuffleNISSound( Boolean mute )  
---  
|  Muffles / Unmuffles all background FX sounds for NIS's  
| _Source:_[[ScarUtil.scar
(870)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
Void Util_Music_CreateSingleLoop( LuaTable non_loopingTracks, LuaTable
loopingTracks, Integer delay )  
---  
|  Plays the non looping piece of music once through, then, after delay, plays
the looping piece of music, looping.  Use this function to setup detailed
playlists in missions.  
| _Source:_[[WXPScarUtil.scar
(631)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
Void Util_NIS_ToggleModifierEvents( Integer titleid )  
---  
|  Toggles all modifier event FX for the player  Use this function to make
NIS's look clean without wierd icons above units' heads  
| _Source:_[[WXPScarUtil.scar
(609)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
Void Util_NoSelectionAbilityButton_Add2Manager( ButtonID button )  
---  
|  Add an Ability Button that you want in the No Selection Visibility Manager
The function Util_NoSelectionAbilityButton_ManageVisible() must be added after
this function is called for anything to happen.  
| _Source:_[[WXPButton.scar
(139)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPButton.scar)  
  
Void Util_NoSelectionAbilityButton_ManageVisible( )  
---  
|  Manages the visibility of Ability Buttons conditional on the user having NO
selection made.  This function should be added once with Rule_Add() or
Rule_AddDelay() in order to avoid lag between having no selection and the
button appearing.  
| _Source:_[[WXPButton.scar
(150)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPButton.scar)  
  
Void Util_NoSelectionAbilityButton_Remove( ButtonID button )  
---  
|  Remove an Ability Button from the No Selection Visibility Manager  This
will remove the button from the manager and hide it if it is visible.  
| _Source:_[[WXPButton.scar
(161)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPButton.scar)  
  
Void Util_ObjectiveComplete( Integer titleid )  
---  
|  Marks the specified objective as completed  Use this function to complete
an objective with the sound  
| _Source:_[[ScarUtil.scar
(824)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
Void Util_ObjectiveComplete( Integer titleid )  
---  
|  Marks the specified objective as completed  Use this function to complete
an objective with the sound  
| _Source:_[[WXPScarUtil.scar
(564)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
Void Util_ObjectiveCreate( LuaTable objectiveTable, boolean primary )  
---  
|  Creates an objective and plays the objective created stinger to accompany
it.  Use this function to create an objective with the sound  
| _Source:_[[ScarUtil.scar
(815)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
Void Util_ObjectiveFail( Integer titleid )  
---  
|  Makes the specified objective as failed  Use this function to fail an
objective with the sound  
| _Source:_[[ScarUtil.scar
(833)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
Void Util_ObjectiveFail( Integer titleid )  
---  
|  Makes the specified objective as failed  Use this function to fail an
objective with the sound  
| _Source:_[[WXPScarUtil.scar
(576)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
Void Util_Ping_LoopingMkr( String pingname, String markername )  
---  
|  Create a looping ping.  Works with the Util_Ping_Stop( ) to allow for the
easy removal of looping pings without having to save pingID variables. Make up
a pingname string and pass it in.  
| _Source:_[[ScarUtil.scar
(719)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
Void Util_Ping_LoopingMkr( String pingname, String markername )  
---  
|  Create a looping ping.  Works with the Util_Ping_Stop( ) to allow for the
easy removal of looping pings without having to save pingID variables. Make up
a pingname string and pass it in. This now also reveals the area underneath
the ping for a short period of time.  
| _Source:_[[WXPScarUtil.scar
(587)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
Void Util_Ping_LoopingPos( String pingname, String markername )  
---  
|  Create a looping ping.  Works with the Util_Ping_Stop( ) to allow for the
easy removal of looping pings without having to save pingID variables. Make up
a pingname string and pass it in.  
| _Source:_[[WXPScarUtil.scar
(502)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
Void Util_Ping_Stop( String pingname )  
---  
|  Stops a looping ping  Works with the Util_Ping_LoopingMkr( ) to allow for
the easy removal of looping pings without having to save pingID variables. Use
the pingname to recall and stop a previously created looping ping  
| _Source:_[[ScarUtil.scar
(735)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
Void Util_RemoveBeaconMarker( Integer beaconID )  
---  
|  Removes an existing Objective Beacon - colour doesn't matter (*snicker*)  
| _Source:_[[WXPScarUtil.scar
(494)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
Void Util_ResetAndRebuild( String building_groupname, String builder_groupname
)  
---  
|  Reset the contruction state for a building and order a builder group to
start rebuilding the structure  The building group must contain one and only
one structure  
| _Source:_[[ScarUtil.scar
(842)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
ButtonID Util_ScarButton_Create( String widgetName, LuaConfig::RefTable
tooltipTable, Boolean visible, Boolean enabled )  
---  
|  Create and Scar Button  Must pass in a valid widget name and table of tga
file references and localized string numbers.  
Example:  
local table1 = {"command_icons/stance_burn", "command_icons/stance_hold",
"command_icons/stance_cease"}  
local table2 = { "$830050", "$830051"}  
  
current acceptible widget names include : "btn_ScarUI"  
  
g_buttonID1 = Util_ScarButton_Create("btn_ScarUI", table1, table2, true,
false)  
  
| _Source:_[[WXPButton.scar
(59)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPButton.scar)  
  
Position Util_ScarPos( Real xpos, Real ypos )  
---  
|  Converts a 2D top down position to a 3D ScarPosition.  3D ScarPositions
have the x axis left to right, the z axis in to out, and the y axis down to up
(y axis represents the height of the terrain). Use this function to convert a
top-down 2D position to a 3D world position.  
  
Note: (0,0) is in the center of the map.  
| _Source:_[[ScarUtil.scar
(128)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
Void Util_SetBloodPitLevel( String bloodpitGroupName, Real level )  
---  
|  Sets the blood level for every blood pit in the group  The level must be in
the [0.0, 1.0] range  
| _Source:_[[WXPScarUtil.scar
(519)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
Void Util_SetIE( Boolean enter )  
---  
|  Sets sounds properly for Intelevents. set true for start of IE and false
for end of IE  
| _Source:_[[ScarUtil.scar
(900)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
Void Util_SGroupAbilityButton_Add2Manager( ButtonID button, String sgroupname
)  
---  
|  Add an Ability Button that you want on an SGROUP to the Visibility Manager
The function Util_SGroupAbilityButton_ManageVisible() must be added after this
function is called for anything to happen.  
| _Source:_[[WXPButton.scar
(75)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPButton.scar)  
  
Void Util_SGroupAbilityButton_Remove( ButtonID button )  
---  
|  Remove an Ability Button from the SGroup Visibility Manager  This will
remove the button from the manager and hide it if it is visible.  
| _Source:_[[WXPButton.scar
(100)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPButton.scar)  
  
Void Util_StartIntel( LuaFunction func )  
---  
|  Play a Intel event.  This function should used instead of Event_Start
because it handles priorities. If an nislet is triggered during an intel
event, the intel event will be cancelled, and if an intel event is triggered
during a nislet, the intel event will be queued.  
| _Source:_[[ScarUtil.scar
(592)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
Void Util_StartNIS( LuaFunction func )  
---  
|  Play a NISlet.  This function should used instead of Event_Start because it
handles priorities. If an nislet is triggered during an intel event, the intel
event will be cancelled, and if an intel event is triggered during a nislet,
the intel event will be queued.  
| _Source:_[[ScarUtil.scar
(584)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
Void Util_Summon( String sgroupname, ScarPosition pos )  
---  
|  Summon an existing squadgroup to a position on the map  Works on spawned or
depspawned group  
| _Source:_[[ScarUtil.scar
(690)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
Void Util_TrackCharacterAndDropPodIn( Integrer playerid, String
characterGroup, String characterBlueprint, String characterDropPodMarkerName )  
---  
|  Tracks a character and, if dead, drop pods a new one in.  Use this function
to track whether the player has a force commander etc. If ever that character
dies, a replacement will drop pod in at the specified marker  
| _Source:_[[ScarUtil.scar
(753)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/ScarUtil.scar)  
  
Void Util_WXP_ObjectiveCreate( LuaTable objectiveTable, boolean primary,
Integer playerID )  
---  
|  Creates an objective and plays the objective created stinger to accompany
it, and flashes the objective button.  Use this function to create an
objective with the sound  
| _Source:_[[WXPScarUtil.scar
(537)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
Void Util_WXP_ObjectiveSubCreate( LuaTable objectiveTable, Integer
parentObjectiveID )  
---  
|  Creates a sub objective and plays the objective created stinger to
accompany it, and flashes the objective button. Pass in the objective ID of
the 'parent' objective  Use this function to create an objective with the
sound  
| _Source:_[[WXPScarUtil.scar
(551)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
**Various**  
---  
**Functions**  
  
Void Actor_Clear( ActorTable actor )  
---  
|  Breaks the relationship between an actor an its sgroup.  Speech played by
this actor after this function call will no longer look for the actor in the
sgroup to play the talk animation. This function also removes the special
sp_idle that is applied to all actors.  
| _Source:_[[Actor.scar
(98)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Actor.scar)  
  
Void Actor_Clear( ActorTable actor )  
---  
|  Breaks the relationship between an actor an its sgroup.  Speech played by
this actor after this function call will no longer look for the actor in the
sgroup to play the talk animation. This function also removes the special
sp_idle that is applied to all actors.  
| _Source:_[[WXPActor.scar
(152)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPActor.scar)  
  
Void Actor_PlaySpeech( ActorTable actor, Integer locID, String optionalPath )  
---  
|  Plays a speech event for a given actor.  **Sounds will be taken from the
data:sound/speech/nis/ folder. If you wish to play a sound from another folder
you must use an optional path (ie. 'speech/single_player/guardsman/morale')  
  
If the speech file is not available, a placeholder time will be calculated for
the message using the number of words and the message will be displayed for
that length of time.  
Actors:  
ACT.Gabriel, ACT.Isador, ACT.Matiel, ACT.Bale, ACT.Sindri, ACT.Orkamungus,
ACT.Macha, ACT.Brom, ACT.Toth, ACT.ScoutMarine, ACT.TacticalMarine,
ACT.SluggaBoy, ACT.Guardsmen, ACT.Ranger, ACT.Apothecary, ACT.Cultist,
ACT.Nob, ACT.Grot, ACT.Corralis, ACT.Servitor, ACT.Warlock,
ACT.Dark_Reaper_Exarch, ACT.EvilIsador  
  
To play speech for a custom actor, pass in a table = { blueprint =
"blueprint_name", icon = "data:icon_path.tga" } for the Actor.  
| _Source:_[[Actor.scar
(124)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Actor.scar)  
  
Void Actor_PlaySpeech( ActorTable actor, Integer locID, String optionalPath )  
---  
|  Plays a speech event for a given actor.  **Sounds will be taken from the
data:sound/speech/nis/ folder. If you wish to play a sound from another folder
you must use an optional path (ie. 'speech/single_player/guardsman/morale')  
  
If the speech file is not available, a placeholder time will be calculated for
the message using the number of words and the message will be displayed for
that length of time.  
Actors:  
ACT.Gabriel, ACT.Isador, ACT.Matiel, ACT.Bale, ACT.Sindri, ACT.Orkamungus,
ACT.Macha, ACT.Brom, ACT.Toth, ACT.ScoutMarine, ACT.TacticalMarine,
ACT.SluggaBoy, ACT.Guardsmen, ACT.Ranger, ACT.Apothecary, ACT.Cultist,
ACT.Nob, ACT.Grot, ACT.Corralis, ACT.Servitor, ACT.Warlock,
ACT.Dark_Reaper_Exarch, ACT.EvilIsador  
  
ACT.Eliphas, ACT.BigMek, ACT.Macabee, ACT.Shas, ACT.Thule, ACT.Mauser,
ACT.Kasrkin, ACT.Assassin, ACT.Techpriest, ACT.Fire_Warrior, ACT.Tau_Ethereal,
ACT.Necron_Lord, ACT.Warp_Spyder, ACT. Archivist, ACT.Harlequin,
ACT.First_Veteran, ACT.Gorgutz, ACT.Avatar  
  
To play speech for a custom actor, pass in a table = { blueprint =
"blueprint_name", icon = "data:icon_path.tga" } for the Actor.  
| _Source:_[[WXPActor.scar
(179)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPActor.scar)  
  
Void Actor_SetFromSGroup( ActorTable actor, String sgroupname )  
---  
|  Assign an sgroup to a actor. Will take the first matching blueprint from
the sgroup.  Actor_SetFromSGroup( ACT.Gabriel, "sg_Gabriel" )  
| _Source:_[[Actor.scar
(65)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Actor.scar)  
  
Void Actor_SetFromSGroup( ActorTable actor, String sgroupname )  
---  
|  Assign an sgroup to a actor. Will take the first matching blueprint from
the sgroup.  Actor_SetFromSGroup( ACT.Gabriel, "sg_Gabriel" )  
| _Source:_[[WXPActor.scar
(119)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPActor.scar)  
  
Void Anim_EnableInfantryOffset( SGroupID sgroup, Boolean enable )  
---  
|  Enables / disables the random infantry offset for all spawned and depsawned
units in an sgroup.  You can use this function for the close up shots of your
nis' to ensure that the units are in the same position that you place them in
the ME. When you first disable the infantry offset, the units will snap to
their original positions so it might be a good idea to hide this behaviour
from the user. When re-enabling this offset, the units will stay in their
current positions until they move (they will not snap, so it should be ok to
call this while the unit is in view)  
  
NOTE: If you disable this: MAKE SURE YOU RE-ENABLE IT, otherwise the units
will not use random offsets ingame.  
| _Source:_[[LuaAnimator.cpp
(494)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaAnimator.cpp)  
  
Void Anim_PlayEGroupAnim( EGroupID egroup, String animname )  
---  
|  
| _Source:_[[LuaAnimator.cpp
(359)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaAnimator.cpp)  
  
Void Anim_PlayEntityAnim( EntityID entity, String animname )  
---  
|  Plays an animation from an entity.  This function can be called through a
CTRL object in NISlets to wait on the animation.  
| _Source:_[[LuaAnimator.cpp
(272)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaAnimator.cpp)  
  
Void Anim_PlaySGroupAnim( SGroupID sgroup, String animname )  
---  
|  
| _Source:_[[LuaAnimator.cpp
(371)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaAnimator.cpp)  
  
Void Anim_PlaySquadAnim( SquadID squad, String animname )  
---  
|  Trigger an anim for all troopers in a squad that are capable of playing the
anim  
| _Source:_[[LuaAnimator.cpp
(314)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaAnimator.cpp)  
  
Void Anim_PlaySyncAnim( SGroupID attacker, SGroupID victim, String killanim,
String deathanim, Real distance )  
---  
|  Find the first entity in the attacking squad group and attack the first
entity in the victim squad group capable of playing the anim.  Example:
Anim_PlaySyncAnim( 'sg_force_commander', 'sg_blood_thirster', 'SyncKill_7',
'SyncDeath_7'  
Also, you will want to make sure the two squads are close to each other since
the sync kill animation is going to 'pop' the units into place.  
| _Source:_[[LuaAnimator.cpp
(409)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaAnimator.cpp)  
  
Void Anim_StopEGroupAnim( EGroupID egroup, String animname )  
---  
|  
| _Source:_[[LuaAnimator.cpp
(365)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaAnimator.cpp)  
  
Void Anim_StopEntityAnim( EntityID entity, String animname )  
---  
|  Force an animation that was started with Anim_PlayEntityAnim to stop if it
is still running  
| _Source:_[[LuaAnimator.cpp
(297)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaAnimator.cpp)  
  
Void Anim_StopSGroupAnim( SGroupID sgroup, String animname )  
---  
|  
| _Source:_[[LuaAnimator.cpp
(377)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaAnimator.cpp)  
  
Void Anim_StopSquadAnim( SquadID squad, String animname )  
---  
|  Force all animations that were started with Anim_PlaySquadAnim to stop if
they are still running  
| _Source:_[[LuaAnimator.cpp
(339)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaAnimator.cpp)  
  
Void blueprint_dump( Void )  
---  
|  Dump animator statistics to a file  
| _Source:_[[luaBlueprintManager.cpp
(161)]](C:\\Projects\\Warhammer\\Src\\Game\\Blueprint/luaBlueprintManager.cpp)  
  
Boolean Camera_ActivateEntityCam( EntityID pEntity, String cameraName, Real
shakeAmount )  
---  
|  Activate the specified camera within the entity.  You can layer this on
other Camera_ActivateEntityCam calls.  
camera name - name of the camera in the model  
shake amount - amount of shake to allow (0-1.0)  
IMPORTANT: Blend time will have unpredictable results if blending to a moving
entity or the camera is animated within the blend time. Use with EXTREME
caution!  
| _Source:_[[LuaCamera.cpp
(562)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaCamera.cpp)  
  
Void Camera_DefaultView( Void )  
---  
|  Resets the camera to default view  
| _Source:_[[LuaCamera.cpp
(344)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaCamera.cpp)  
  
Boolean Camera_DisableEntityCam( Real blendTime )  
---  
|  Disable any playing entity cameras started with Camera_ActivateEntityCam
blend time - time to blend to default camera  
  
| _Source:_[[LuaCamera.cpp
(599)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaCamera.cpp)  
  
Void Camera_Dump( Void )  
---  
|  Print current camera settings.  
| _Source:_[[LuaCamera.cpp
(288)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaCamera.cpp)  
  
Void Camera_FocusOnTargetEGroup( EGroupID egroupID, Real secs )  
---  
|  Focus the camera on a target enitity group.  This function MUST be called
through a CTRL object in NISlets if secs is greater then zero.  
  
| _Source:_[[LuaCamera.cpp
(255)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaCamera.cpp)  
  
Void Camera_FocusOnTargetPos( Position targetpos, Real secs )  
---  
|  Focus the camera on a target position.  This function MUST be called
through a CTRL object in NISlets if secs is greater then zero.  
IMPORTANT: This function does not lock user input. If this function is called
through a CTRL Camera_SetInputEnabled(false) should almost certainly be
called!  
| _Source:_[[LuaCamera.cpp
(179)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaCamera.cpp)  
  
Void Camera_FocusOnTargetSGroup( SGroupID sgroupID, Real secs )  
---  
|  Focus the camera on a target squad group.  This function MUST be called
through a CTRL object in NISlets if secs is greater then zero.  
  
| _Source:_[[LuaCamera.cpp
(206)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaCamera.cpp)  
  
Boolean Camera_GetInputEnabled( Void )  
---  
|  Returns the enabled/disabled state of the camera input.  
| _Source:_[[LuaCamera.cpp
(333)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaCamera.cpp)  
  
Boolean Camera_IsEntityOnScreen( EntityID entity )  
---  
|  Returns true if an entity is on screen  IMPORTANT: This function does not
check the FOW. It will return true even if the item is not revealed in FOW  
| _Source:_[[LuaCamera.cpp
(425)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaCamera.cpp)  
  
Boolean Camera_IsInFollowMode( Void )  
---  
|  Returns true if the camera is focused on and set to follow an entity
(apostrophe command)  
| _Source:_[[LuaCamera.cpp
(487)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaCamera.cpp)  
  
Boolean Camera_IsSquadOnScreen( SquadID squad )  
---  
|  Returns true if any entities in the squad are on screen  IMPORTANT: This
function does not check the FOW. It will return true even if the item is not
revealed in FOW  
| _Source:_[[LuaCamera.cpp
(471)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaCamera.cpp)  
  
Void Camera_SetDeclination( Real declination )  
---  
|  Set the camera's declination immediately  Specify declination as a value
between 0-360 degrees IMPORTANT: This function has the potential to affect the
camera's declination as well.  
| _Source:_[[LuaCamera.cpp
(406)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaCamera.cpp)  
  
Void Camera_SetDistance( Real distance )  
---  
|  Set the camera's zoom distance (in metres) immediately  IMPORTANT: This
function has the potential to affect the camera's declination as well.  
| _Source:_[[LuaCamera.cpp
(392)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaCamera.cpp)  
  
Void Camera_SetInputEnabled( Boolean enabled )  
---  
|  Enables / Disables camera input.  Disable the camera input to block all
camera commands from the game.  
| _Source:_[[LuaCamera.cpp
(322)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaCamera.cpp)  
  
Void Camera_SetOrbit( Real orbit )  
---  
|  Set the camera's orbit immediately  Specify orbit as a value between 0-360
degrees IMPORTANT: This function has the potential to affect the camera's
declination as well.  
| _Source:_[[LuaCamera.cpp
(374)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaCamera.cpp)  
  
Void Camera_SetTarget( Position target )  
---  
|  Set the camera's target position immediately  IMPORTANT: This function has
the potential to affect the camera's declination as well.  
| _Source:_[[LuaCamera.cpp
(360)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaCamera.cpp)  
  
Void Camera_SGActivateEntityCam( SGroupID pSGroup, String cameraName, Real
shakeAmount )  
---  
|  Activate the specified camera within the entity.  You can layer this on
other Camera_SGActivateEntityCam calls.  
camera name - name of the camera in the model  
shake amount - amount of shake to allow (0-1.0)  
IMPORTANT: Blend time will have unpredictable results if blending to a moving
entity or the camera is animated within the blend time. Use with EXTREME
caution!  
| _Source:_[[LuaCamera.cpp
(626)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaCamera.cpp)  
  
Void Camera_SGDisableEntityCam( Real blendTime )  
---  
|  Disable any playing entity cameras started with Camera_SGActivateEntityCam
blend time - time to blend to default camera  
  
| _Source:_[[LuaCamera.cpp
(637)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaCamera.cpp)  
  
Void Camera_Shake( Position epicentre, Real timeSecs, Real intensity, Real
radius, Real falloff )  
---  
|  Shake that hot camera!  epicentre - origin of camera shake. as you move
away from this origin, the shake is less intense.  
timeSecs - duration of the shake  
intesity - intesity of the shake.  
radius - the extents of the shake from the epicentre  
falloff - the amount of shake that the camera loses as it gets further from
the epicentre  
  
NOTE: You should not call this function directly from your mission scripts.
You should use the functions in CameraShake.scar  
| _Source:_[[LuaCamera.cpp
(505)]](C:\\Projects\\Warhammer\\Src\\Game\\GameEngine/LuaLibs/LuaCamera.cpp)  
  
Void Cmd_BuildSquad( String egroupName, String squadBlueprintToBuild )  
---  
|  The squadBlueprintToBuild is the name of the squad you want to build from
the building.  
| _Source:_[[WXPCommand.scar
(102)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPCommand.scar)  
  
Boolean Cmd_EGroupCastAbilitySelf( String groupName, String abilityName )  
---  
|  Checks the egroup for all entities that can cast the ability and has those
entities casts on themselves  
| _Source:_[[WXPCommand.scar
(9)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPCommand.scar)  
  
Void Cmd_EGroupRelocateMarker( String groupName, String markerName, Integer
searchRadius )  
---  
|  Relocates every entity in the group that can relocate to the closest free
spot withing 'searchRadius' meters of marker 'markerName'  
| _Source:_[[WXPCommand.scar
(36)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPCommand.scar)  
  
Void Cmd_EGroupRelocatePosition( String groupName, ScarPosition position,
Integer searchRadius )  
---  
|  Relocates every entity in the group that can relocate to the closest free
spot within 'searchRadius' meters of 'position'.  
| _Source:_[[WXPCommand.scar
(22)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPCommand.scar)  
  
Boolean Cmd_EntityCastAbilityMarker( String egroupname, String abilityname,
String targetmarker )  
---  
|  Checks the egroup for an entity that can cast the ability and casts it at
the marker. Returns false if no items in the group can cast.  
| _Source:_[[WXPCommand.scar
(90)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPCommand.scar)  
  
Boolean Cmd_EntityCastAbilityPos( String egroupname, String abilityname,
ScarPosition targetpos )  
---  
|  Checks the egroup for an entity that can cast the ability and casts it on
the target pos. Returns false if no items in the group can cast.  
| _Source:_[[WXPCommand.scar
(75)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPCommand.scar)  
  
Void Cmd_HarvestSpawnSlotA( String sgroupname )  
---  
|  Send a spawn slot A command to a harvester unit  Spawn the unit linked to
the spawnslot of the harvester unit  
| _Source:_[[WXPCommand.scar
(121)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPCommand.scar)  
  
Void Cmd_HarvestSpawnSlotB( String sgroupname )  
---  
|  Send a spawn slot A command to a harvester unit  Spawn the unit linked to
the spawnslot of the harvester unit  
| _Source:_[[WXPCommand.scar
(141)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPCommand.scar)  
  
Void Cmd_HarvestSpawnSlotC( String sgroupname )  
---  
|  Send a spawn slot A command to a harvester unit  Spawn the unit linked to
the spawnslot of the harvester unit  
| _Source:_[[WXPCommand.scar
(161)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPCommand.scar)  
  
Void Cmd_MoveToPosOffset( String groupName, ScarPosition position, Integer
offset, Real distance )  
---  
|  The offset is a number from 0 to 7 and indicates a location around
'position' as follows:  
7 0 1  
6 pos 2  
5 4 3  
| _Source:_[[WXPCommand.scar
(44)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPCommand.scar)  
  
Void Cmd_MoveToSGroupOffset( String groupName, String targetGroupName, Integer
offset, Real distance )  
---  
|  The the target SGroup can only have one squad in it. The offset is a number
from 0 to 7 and indicates a location around the target sgroup (oriented based
on that group's orientation) as follows:  
7 0 1  
6 pos 2  
5 4 3  
| _Source:_[[WXPCommand.scar
(60)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPCommand.scar)  
  
Void Cmd_SquadEntrench( String sgroupname )  
---  
|  Tell a squad to entrench.  The given unit should have an squad entrench
extension.  
| _Source:_[[WXPCommand.scar
(178)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPCommand.scar)  
  
Void Cmd_SquadUproot( String sgroupname )  
---  
|  Tell a squad to uproot.  The given unit should have an squad entrench
extension.  
| _Source:_[[WXPCommand.scar
(195)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPCommand.scar)  
  
Void Cpu_SetDifficulty( PlayerID player, Integer difficulty )  
---  
|  Set the AI difficulty setting of this player  AD_Easy  
AD_Standard  
AD_Hard  
AD_Advanced  
AD_Insane  
  
| _Source:_[[LuaCpuInterface.cpp
(106)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/CpuPlayer/LuaCpuInterface.cpp)  
  
Integer Difficulty_Get( )  
---  
|  Returns the difficulty level for the mission (DIFFICULTY_EASY,
DIFFICULTY_NORMAL or DIFFICULTY_HARD)  
| _Source:_[[DifficultyLevel.scar
(19)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/DifficultyLevel.scar)  
  
Integer Difficulty_Get( )  
---  
|  Returns the difficulty level for the mission (DIFFICULTY_EASY,
DIFFICULTY_NORMAL or DIFFICULTY_HARD)  
| _Source:_[[WXPDifficultyLevel.scar
(19)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPDifficultyLevel.scar)  
  
Void Difficulty_SetForAll( Integer difficultlevel )  
---  
|  Set the difficulty level for all players in a mission  This function should
be called to set the difficulty level for all players in the mission. Note
that it WILL NOT modify attributes for the player themselves, just everyone
else. Values for difficulty are: 0 = easy, 1 = normal, 2 = hard  
| _Source:_[[DifficultyLevel.scar
(36)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/DifficultyLevel.scar)  
  
Void Difficulty_SetForAll( Integer difficultlevel )  
---  
|  Set the difficulty level for all players in a mission  This function should
be called to set the difficulty level for all players in the mission. Note
that it WILL NOT modify attributes for the player themselves, just everyone
else. Values for difficulty are: 0 = easy, 1 = normal, 2 = hard  
| _Source:_[[WXPDifficultyLevel.scar
(36)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPDifficultyLevel.scar)  
  
Void Difficulty_SetForPlayer( PlayerID playerId, Integer difficultlevel )  
---  
|  Set the difficulty level for one player  This function should be called to
set the difficulty level for a single player in a mission. Values for
difficulty are: 0 = easy, 1 = normal, 2 = hard  
| _Source:_[[DifficultyLevel.scar
(48)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/DifficultyLevel.scar)  
  
Void Difficulty_SetForPlayer( PlayerID playerId, Integer difficultlevel )  
---  
|  Set the difficulty level for one player  This function should be called to
set the difficulty level for a single player in a mission. Values for
difficulty are: 0 = easy, 1 = normal, 2 = hard  
| _Source:_[[WXPDifficultyLevel.scar
(48)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPDifficultyLevel.scar)  
  
Boolean EBP_Exists( String name )  
---  
|  Returns true if an entity blueprint exists with the given name.  
| _Source:_[[LuaBlueprint.cpp
(210)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaBlueprint.cpp)  
  
Boolean EGroup_HasModifier( String groupName, String modifierType, Boolean all
)  
---  
|  Returns whether all or any of the entities in the group have the specified
modifier applied to them.  If 'all' is true, all entities must have the
modifier applied for the function to return true. If 'all' is false, at least
one entity must have the modifier.  
| _Source:_[[WXPGroups.scar
(13)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPGroups.scar)  
  
Integer Modifier_ApplyToEntity( ScarModifier modifier, EntityID entity )  
---  
|  Applies an entity modifier to an entity.  
| _Source:_[[LuaModifier.cpp
(215)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaModifier.cpp)  
  
Integer Modifier_ApplyToPlayer( ScarModifier modifier, PlayerID player )  
---  
|  Applies a player modifier to a player.  
| _Source:_[[LuaModifier.cpp
(240)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaModifier.cpp)  
  
Integer Modifier_ApplyToSquad( ScarModifier modifier, SquadID squad )  
---  
|  Applies a squad modifier to a squad.  
| _Source:_[[LuaModifier.cpp
(190)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaModifier.cpp)  
  
ScarModifier Modifier_Create( Integer applicationType, String modtype, Integer
usageType, Boolean exclusive, Real value, String extname )  
---  
|  Returns a modifier that you can apply to stuff.  applicationType :
MAT_EntityType, MAT_Entity, MAT_Player, MAT_Squad, MAT_SquadType, or
MAT_WeaponType.  
modtype : Name of modifier from the modifiers table in the attribute editor.  
usageType : MUT_Addition, MUT_Multiplication, MUT_Percentage or MUT_Enable.  
exclusive :  
value : The value for the modifier.  
extname : The name of the entity/squad/weapon blueprint for when the
applicationType is MAT_EntityType, MAT_SquadType or MAT_WeaponType.  
| _Source:_[[LuaModifier.cpp
(111)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaModifier.cpp)  
  
Void Modifier_Destroy( ScarModifier modifier )  
---  
|  Todo.  
| _Source:_[[LuaModifier.cpp
(156)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaModifier.cpp)  
  
Void Modifier_EGroup_FX_Enable( EGroupID egroup, String modifierName, Boolean
bEnable )  
---  
|  Enable / Disable a particular modifier FX for all items in a group  Pass
iModifier_EGroup_FX_Enablen the egroup, along with the name of the FX (Entity)
Modifier, and whether to disable (0) or enable (1) it  
| _Source:_[[LuaModifier.cpp
(342)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaModifier.cpp)  
  
Boolean Modifier_Exists( Integer modifierID )  
---  
|  Checks for the existance of a modifier.  
| _Source:_[[LuaModifier.cpp
(265)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaModifier.cpp)  
  
Void Modifier_FX_Enable( EntityID entity, String modifierName, Boolean bEnable
)  
---  
|  Enable / Disable a particular modifier FX for a single entity  Pass
iModifier_EGroup_FX_Enablen the egroup, along with the name of the FX (Entity)
Modifier, and whether to disable (0) or enable (1) it  
| _Source:_[[LuaModifier.cpp
(323)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaModifier.cpp)  
  
Boolean Modifier_IsAppliedToEntity( EntityID entity, String modifierType )  
---  
|  Returns whether an entity has the specified modifier  
| _Source:_[[LuaModifier.cpp
(412)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaModifier.cpp)  
  
Void Modifier_Player_FX_Enable( PlayerID player, String modifierName, Boolean
enable )  
---  
|  Enabled or disable a particular modifier FX for all entities owned by a
player  
| _Source:_[[LuaModifier.cpp
(402)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaModifier.cpp)  
  
Void Modifier_Remove( Integer modID )  
---  
|  Remove an applied modifier.  You will need the modID returned from
Modifier_ApplyToPlayer etc  
| _Source:_[[LuaModifier.cpp
(280)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaModifier.cpp)  
  
Void Modifier_SGroup_FX_Enable( SGroupID sgroup, String modifierName, Boolean
bEnable )  
---  
|  Enable / Disable a particular modifier FX for all items in a group  Pass in
the sgroup, along with the name of the FX (Entity) Modifier, and whether to
disable (0) or enable (1) it  
| _Source:_[[LuaModifier.cpp
(357)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaModifier.cpp)  
  
Void Modifier_SGroup_FX_Toggle( SGroupID sgroup, String modifierName )  
---  
|  Toggle a particular modifier FX for all items in a group  Pass in the
sgroup, along with the name of the FX (Entity) Modifier to toggle  
| _Source:_[[LuaModifier.cpp
(377)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaModifier.cpp)  
  
Void ModifierUtil_ApplyToEGroup( EGroupID groupid, Modifier modifier, Boolean
apply )  
---  
|  Applys/Removes a modifier to an egroup  
| _Source:_[[Modifiers.scar
(160)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Modifiers.scar)  
  
Void ModifierUtil_ApplyToSGroup( SGroupID groupid, Modifier modifier, Boolean
apply )  
---  
|  Applys/Removes a modifier to a squadgroup  
| _Source:_[[Modifiers.scar
(141)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Modifiers.scar)  
  
Integer ModifierUtil_GetEntityApplierIndex( Modifier modifier, EntityID
entityid )  
---  
|  Returns the applier table index for a given modifier.  Returns zero if
applier for modifier is not found.  
| _Source:_[[Modifiers.scar
(107)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Modifiers.scar)  
  
Integer ModifierUtil_GetEntityApplierIndex( Modifier modifier, PlayerID
playerid )  
---  
|  Returns the applier table index for a given modifier.  Returns zero if
applier for modifier is not found.  
| _Source:_[[Modifiers.scar
(116)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Modifiers.scar)  
  
Integer ModifierUtil_GetSquadApplierIndex( Modifier modifier, SquadID squadid
)  
---  
|  Returns the applier table index for a given modifier.  Returns zero if
applier for modifier is not found.  
| _Source:_[[Modifiers.scar
(98)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Modifiers.scar)  
  
Void ModifierUtil_ToggleFX( Modifier modifier )  
---  
|  Toggles the fx for the specified modifer  
| _Source:_[[Modifiers.scar
(176)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Modifiers.scar)  
  
Void Objective_AddPlayer( LuaTable obj_table, Boolean is_primary_obj, PlayerID
player )  
---  
|  Add a new objective using an objective table and associates it with a
specific player  Example obj_table:  
obj_table = { title_id = 400009, short_desc_id = 400010, help_tip_id = 400011
}  
| _Source:_[[WXPUI.scar
(11)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPUI.scar)  
  
PingID Objective_PingMarker( Integer title_id, String marker_name, Boolean
is_looping, String ping_type )  
---  
|  Associates a ping with an objective  The ping will be shown at the
specified marker on the mini map in the objectives dialog when the objective
it is associated with is selected. Use ping_type 'attack' for attack pings,
otherwise default ping will be used.  
| _Source:_[[WXPUI.scar
(63)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPUI.scar)  
  
PingID Objective_PingPosition( Integer title_id, ScarPosition position,
Boolean is_looping, String ping_type )  
---  
|  Associates a ping with an objective  The ping will be shown at the
specified position on the mini map in the objectives dialog when the objective
it is associated with is selected. Use ping_type 'attack' for attack pings,
otherwise default ping will be used.  
| _Source:_[[WXPUI.scar
(41)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPUI.scar)  
  
Void Objective_SubAdd( LuaTable obj_table, Integer parent_id )  
---  
|  Add a new sub objective using an objective table and associates it with the
specified parent objective  Please note the only one level of sub objectives
is supported (i.e. an objective cannot be added as a sub objective of an
existing sub objective)  
  
Example obj_table:  
obj_table = { title_id = 400009, short_desc_id = 400010, help_tip_id = 400011
}  
| _Source:_[[WXPUI.scar
(27)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPUI.scar)  
  
Void Restrict_SpaceMarines( PlayerID playerId, Integer level )  
---  
|  Applies restrictions for space marines. You should call this at the
begining of your mission for Player 1.  
| _Source:_[[Restrict.scar
(110)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Restrict.scar)  
  
Boolean SBP_Exists( String name )  
---  
|  Returns true if a squad blueprint exists with the given name.  
| _Source:_[[LuaBlueprint.cpp
(216)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaBlueprint.cpp)  
  
Void Setup_SetPlayerName( PlayerID player, LocString name )  
---  
|  Set the UI name of a given player. Name can be a localized string "$10020"
or a normal string "PlayerName".  
| _Source:_[[LuaGameSetup.cpp
(86)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaGameSetup.cpp)  
  
Void Setup_SetPlayerRace( PlayerID player, String racename )  
---  
|  Set the race for a given player. Use World_GetRaceIndex() to get the race
index from the ME name.  
| _Source:_[[LuaGameSetup.cpp
(64)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaGameSetup.cpp)  
  
Void Unrestrict_AddOnWithAlerts( PlayerID playerId, blueprint addon_blueprint,
locID eventcuedescription_locId, locID dialog_locId )  
---  
|  Unrestricts a specific addon and gives an intelevent style dialog and an
event cue with it. Pass in "none" for event cue or dialog in order to not
display the alerts  
| _Source:_[[Restrict.scar
(137)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Restrict.scar)  
  
Void Unrestrict_BuildingWithAlerts( PlayerID playerId, blueprint
building_blueprint, locID eventcuedescription_locId, locID dialog_locId )  
---  
|  Unrestricts a specific building and gives an intelevent style dialog and an
event cue with it. Pass in "none" for event cue or dialog in order to not
display the alerts  
| _Source:_[[Restrict.scar
(121)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Restrict.scar)  
  
Void Unrestrict_ResearchWithAlerts( PlayerID playerId, blueprint
research_blueprint, locID eventcuedescription_locId, locID dialog_locId )  
---  
|  Unrestricts a specific research and gives an intelevent style dialog and an
event cue with it. Pass in "none" for event cue or dialog in order to not
display the alerts  
| _Source:_[[Restrict.scar
(154)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Restrict.scar)  
  
Void Unrestrict_SquadWithAlerts( PlayerID playerId, blueprint squad_blueprint,
locID eventcuedescription_locId, locID dialog_locId )  
---  
|  Unrestricts a specific squad and gives an intelevent style dialog and an
event cue with it. Pass in "none" for event cue or dialog in order to not
display the alerts  
| _Source:_[[Restrict.scar
(173)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Restrict.scar)  
  
Void Unrestrict_WeaponWithAlerts( PlayerID playerId, blueprint
weapon_blueprint, locID eventcuedescription_locId, locID dialog_locId )  
---  
|  Unrestricts a specific weapon and gives an intelevent style dialog and an
event cue with it. Pass in "none" for event cue or dialog in order to not
display the alerts  
| _Source:_[[Restrict.scar
(190)]](C:\\Projects\\Warhammer\\Root\\W40K\\Data\\Scar/Restrict.scar)  
  
**W40k**  
---  
**Functions**  
  
Boolean Camera_HasPanned( Real secs )  
---  
|  Returns true if the camera has recieved commands in the last number of
seconds.  
| _Source:_[[LuaW40k.cpp
(808)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
Boolean Camera_HasReset( Real secs )  
---  
|  Returns true if the camera has recieved commands in the last number of
seconds.  
| _Source:_[[LuaW40k.cpp
(816)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
Boolean Camera_HasRotated( Real secs )  
---  
|  Returns true if the camera has recieved commands in the last number of
seconds.  
| _Source:_[[LuaW40k.cpp
(799)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
Boolean Camera_HasZoomed( Real secs )  
---  
|  Returns true if the camera has recieved commands in the last number of
seconds.  
| _Source:_[[LuaW40k.cpp
(791)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
Boolean Misc_DetectKeyboardInput( Void )  
---  
|  Returns true if the app has had any keyboard input in the last second  
| _Source:_[[LuaW40k.cpp
(1004)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
Boolean Misc_DetectMouseInput( Void )  
---  
|  Returns true if the app has had any mouse input in the last second  
| _Source:_[[LuaW40k.cpp
(993)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
Position Misc_GetMouseOnTerrain( Void )  
---  
|  Returns the world position of the mouse on the terrain  
| _Source:_[[LuaW40k.cpp
(897)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
EntityID Misc_GetMouseOverEntity( Void )  
---  
|  Returns the entity under the mouse (if any)  
| _Source:_[[LuaW40k.cpp
(876)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
Void Misc_GetSelectedEntities( EGroupID group )  
---  
|  Clears a given egroup and adds the current selection to the group  
| _Source:_[[LuaW40k.cpp
(931)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
Void Misc_GetSelectedSquads( SGroupID group )  
---  
|  Clears a given egroup and adds the current selection to the group  
| _Source:_[[LuaW40k.cpp
(949)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
Boolean Misc_IsEntitySelected( EntityID entity )  
---  
|  Returns true if an entity is currently selected  
| _Source:_[[LuaW40k.cpp
(968)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
Boolean Misc_IsMouseOverEntity( Void )  
---  
|  Returns true if the mouse is over an entity  
| _Source:_[[LuaW40k.cpp
(925)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
Boolean Misc_IsSquadSelected( SquadID squad )  
---  
|  Returns true if a squad is currently selected  
| _Source:_[[LuaW40k.cpp
(980)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
Void W40k_AssignHotkeyEGroup( EGroupID egroup, Integer nGroupNumber )  
---  
|  Assign a group number [0,9] to the first entity of an egroup.  
| _Source:_[[LuaW40k.cpp
(322)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
Void W40k_AssignHotkeySGroup( SGroupID sgroup, Integer nGroupNumber )  
---  
|  Assign a group number [0,9] to a squad group  
| _Source:_[[LuaW40k.cpp
(336)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
Void W40k_Autosave( LocString savename )  
---  
|  Autosaves the current mission to the player:campaign folder.  Must provide
a UI name  
| _Source:_[[LuaW40k.cpp
(598)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
Void W40k_CacheSpeech( Integer rangeBegin, Integer rangeEnd )  
---  
|  Precache a range of speech files.  This is useful for preloading sounds at
the begining of the mission so they arent loaded during the NISlets.  
| _Source:_[[LuaW40k.cpp
(489)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
Void W40k_CampaignNextMission( String missionFilename )  
---  
|  Sets the next mission for the current campaign  Can only be used with
campaign games. Will fail if and empty mission is specified or the specified
mission does not exist in the current campaign.  
| _Source:_[[LuaW40k.cpp
(759)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
Void W40k_EnableInput( Boolean enabled )  
---  
|  Enables/Disables all input EXCEPT for ESC and F10.  
| _Source:_[[LuaW40k.cpp
(365)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
Void W40k_EnableSelectionUI( Boolean enable )  
---  
|  Enableds/disables all selection ui  
| _Source:_[[LuaW40k.cpp
(404)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
Void W40k_HideSystemMessage( LocString msg )  
---  
|  Removes a message added by W40k_ShowSystemMessage.  
| _Source:_[[LuaW40k.cpp
(582)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
Void W40k_ImageFade( String texture, Real in, Real lifetime, Real out )  
---  
|  Fade a background image in then out. You cannot WAIT on this function.
texture filename is relative to the data:art/ui/ingame/image_fades/ folder  
| _Source:_[[LuaW40k.cpp
(525)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
Boolean W40k_IsLetterboxed( Void )  
---  
|  Returns true if the ui is in letterbox mode  
| _Source:_[[LuaW40k.cpp
(386)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
Void W40k_Letterbox( Boolean on, Real timeSecs )  
---  
|  Enters/Exits letterbox mode in amount of time specified by timeSecs.  This
function can be called through a CTRL object in NISlets.  
| _Source:_[[LuaW40k.cpp
(374)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
Zone::ID W40k_NoBuildZoneMarker( String markerFrom, String markerTo )  
---  
|  Marks the rectangular area between the two markers as a no build zone.
'markerFrom' is the lower left corner of the rectangular zone, 'markerTo' is
the upper right (i.e. the from marker needs to be to the left of and below the
to marker). The zone will also not be created if parts (or all) of the area
over which it is being created already is no build (we don't track who gave no
build, therefore we wouldn't know if it's ok to get rid of it come removal
time).  
| _Source:_[[LuaW40k.cpp
(690)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
Zone::ID W40k_NoBuildZonePosition( Position positionFrom, Position positionTo
)  
---  
|  Marks the rectangular area between the two points as a no build zone.
'positionFrom' is the lower left corner of the rectangular zone, 'positionTo'
is the upper right (i.e. the from position needs to be to the left of and
below the to position). The zone will also not be created if parts (or all) of
the area over which it is being created already is no build (we don't track
who gave no build, therefore we wouldn't know if it's ok to get rid of it come
removal time).  
| _Source:_[[LuaW40k.cpp
(668)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
Void W40k_NoBuildZoneRemove( Zone::ID zoneID )  
---  
|  Removes a no build zone.  
| _Source:_[[LuaW40k.cpp
(712)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
Void W40k_PlayMovie( String moviename )  
---  
|  Starts a movie. Use the shortname for moviename (ie mymovie) with no
extension.  This function call be called through a CTRL object and waited on  
| _Source:_[[LuaW40k.cpp
(743)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
Void W40k_SelectEGroup( EGroupID group )  
---  
|  Select the first spawned entity in an egroup. Clears current selection.  
| _Source:_[[LuaW40k.cpp
(346)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
Void W40k_SelectionFocus( Void )  
---  
|  Cycle focus through current selection.  This is the same as using the
aposophre key to focus on an entity. It is known that this feature does not
work well on vehicles. I would recommend not using it for such.  
| _Source:_[[LuaW40k.cpp
(518)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
Void W40k_SelectSGroup( SGroupID group )  
---  
|  Select all spawned squads in an sgroup. Clears current selection.  
| _Source:_[[LuaW40k.cpp
(357)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
Void W40k_ShowSystemMessage( LocString msg )  
---  
|  Shows a system message in the area where Game Paused text appears/  Call
W40k_HideSystemMessage to remove the message.  
| _Source:_[[LuaW40k.cpp
(569)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
Void W40k_SwitchToPlayer( PlayerID pPlayer, Boolean enablePrevAI )  
---  
|  \- Switch to the specified player  Set enablePrevAI to enable the AI for
the abandoned player, or false to leave it off.  
| _Source:_[[LuaW40k.cpp
(506)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
Void W40k_UnlockInputOnLetterBox( Void )  
---  
|  Unlocks user/camera input during letterbox. This should be used for debug
only  
| _Source:_[[LuaW40k.cpp
(394)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
Void World_ClearPersistentBodies( Void )  
---  
|  Clears all persistent bodies from the world  
| _Source:_[[LuaW40k.cpp
(1015)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
Void World_FXEvent( String filename, Position pos )  
---  
|  Triggers an event file at the given location.  The event file must be
prepended with "data:Art/Events" and the directory it's in (if not in the
Events directory). The file extension can be omitted.  
Example:
World_FXEvent("data:Art/Events/Unit_Upgrade_Morale_FX/Reinforce_Trooper",
World_Pos(0,0,0))  
| _Source:_[[LuaW40k.cpp
(827)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
Void World_FXEventDestroy( Integer event )  
---  
|  Destroy/Stop an event that was started with World_FXEvent  Pass in the
result of World_FXEvent  
| _Source:_[[LuaW40k.cpp
(866)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
Integer World_FXEventLooping( String filename, Position pos )  
---  
|  Triggers an event file at the given location (relative to Art/Events
without extension folder)  Example:  
  
World_FXEvent("movedest" World_Pos(0,0,0))  
Plays the MoveFX event at location(0,0,0)  
| _Source:_[[LuaW40k.cpp
(859)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
Void World_FXEventSquad( String filename, SGroupID sgroup )  
---  
|  Triggers an event file at the location of every entity belonging to every
squad in the group  The event file must be prepended with "data:Art/Events"
and the directory it's in (if not in the Events directory). The file extension
can be omitted.  
Example: World_FXEventSquad("my_group",
"data:Art/Events/Unit_Upgrade_Morale_FX/Reinforce_Trooper")  
| _Source:_[[LuaW40k.cpp
(835)]](C:\\Projects\\Warhammer\\Src\\Game\\W40k/Src/LuaLibs/LuaW40k.cpp)  
  
**World**  
---  
**Functions**  
  
Void World_ClearUsableBodies( Void )  
---  
|  Clears all the usable bodies from the world.  
| _Source:_[[LuaWorld.cpp
(417)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaWorld.cpp)  
  
ScarColor World_Color( Integer r, Integer g, Integer b )  
---  
|  
| _Source:_[[LuaWorld.cpp
(238)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaWorld.cpp)  
  
Real World_DistanceEGroupToPoint( EGroupID egroup, Position p1, Boolean
closest )  
---  
|  Get the distance between a squad group and a point.  Pass in true for 3rd
parameter to get the closest point and pass in false to get the furthest
point. The closest/furthest point is calculated on a per entity basis. So the
closest distance would be that of the closest entity.  
Also note, it is an error to call this function with an empty group.  
  
| _Source:_[[LuaWorld.cpp
(137)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaWorld.cpp)  
  
Real World_DistancePointToPoint( Position p1, Position p2 )  
---  
|  Get the distance between two points.  
| _Source:_[[LuaWorld.cpp
(126)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaWorld.cpp)  
  
Real World_DistanceSGroupToPoint( SGroupID sgroup, Position p1, Boolean
closest )  
---  
|  Get the distance between a squad group and a point.  Pass in true for 3rd
parameter to get the closest point and pass in false to get the furthest
point. The closest/furthest point is calculated on a per squadron basis. So
the closest distance would be that of the closest squadron.  
It is an error to call this function with an empty group. Check the group size
with SquadGroup_Count( ) first.  
| _Source:_[[LuaWorld.cpp
(182)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaWorld.cpp)  
  
Boolean World_DoesRaceUseRequisition( Integer race_index )  
---  
|  Determines if the specified race uses requisition.  Given a race index,
returns true if the race uses requisition, and false otherwise (e.g., Necron
use power).  
| _Source:_[[LuaWorld.cpp
(295)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaWorld.cpp)  
  
Void World_EnablePlayerToPlayerFOW( PlayerID p0, PlayerID p1, Boolean enable )  
---  
|  Enables or disables the fog of war between these two players  
| _Source:_[[LuaWorld.cpp
(301)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaWorld.cpp)  
  
Real World_GetGameTime( Void )  
---  
|  Return the total game time in seconds.  
| _Source:_[[LuaWorld.cpp
(68)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaWorld.cpp)  
  
Integer World_GetNumStrategicObjectives( Void )  
---  
|  Returns the number of strategic objectives on this map  
| _Source:_[[LuaWorld.cpp
(244)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaWorld.cpp)  
  
Integer World_GetNumStrategicPoints( Void )  
---  
|  Returns the number of strategic points with blueprint strategic_point_flag
on this map  
| _Source:_[[LuaWorld.cpp
(218)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaWorld.cpp)  
  
PlayerID World_GetPlayerAt( Integer index )  
---  
|  \- Returns the player at a given zero based index.  
| _Source:_[[LuaWorld.cpp
(98)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaWorld.cpp)  
  
Integer World_GetPlayerCount( Void )  
---  
|  Return the total number of players in the world  
| _Source:_[[LuaWorld.cpp
(74)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaWorld.cpp)  
  
Integer World_GetPlayerIndex( PlayerID player )  
---  
|  \- Returns the player index given the Player*  
| _Source:_[[LuaWorld.cpp
(110)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaWorld.cpp)  
  
Integer World_GetPossibleBuildingsCount( Integer race_index )  
---  
|  Returns the number of types of buildings a race can build  
| _Source:_[[LuaWorld.cpp
(194)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaWorld.cpp)  
  
String World_GetPossibleBuildingsName( Integer race_index, Integer
building_index )  
---  
|  Returns the name of a chosen building for a race  
| _Source:_[[LuaWorld.cpp
(200)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaWorld.cpp)  
  
Integer World_GetPossibleSquadsCount( Integer race_index )  
---  
|  Returns the number of types of squads a race can build  
| _Source:_[[LuaWorld.cpp
(206)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaWorld.cpp)  
  
String World_GetPossibleSquadsName( Integer race_index, Integer squad_index )  
---  
|  Returns the blueprint name of a chosen squad for a race  
| _Source:_[[LuaWorld.cpp
(212)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaWorld.cpp)  
  
Integer World_GetRaceIndex( String racename )  
---  
|  Returns the race index of a race, given its name (from the ME).  Valid race
names for W40K / DXP2 are "space_marine_race", "chaos_marine_race",
"ork_race", "guard_race", "eldar_race", "necron_race", or "tau_race".  
| _Source:_[[LuaWorld.cpp
(269)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaWorld.cpp)  
  
Integer World_GetRand( Integer min, Integer max )  
---  
|  Returns a random integer with range [min, max]  It is recomended you use
this instead of luas math.random function  
| _Source:_[[LuaWorld.cpp
(266)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaWorld.cpp)  
  
Position World_GetSpawnablePosition( Position around, EntityID entity )  
---  
|  \- Given any position in the world, this function will return position safe
for spawning a given entity  
| _Source:_[[LuaWorld.cpp
(75)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaWorld.cpp)  
  
Void World_GetStrategicPoints( EGroupID egroup )  
---  
|  Adds all of the world-owned strategic points to the given egroup  
| _Source:_[[LuaWorld.cpp
(453)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaWorld.cpp)  
  
Boolean World_IsGameOver( Void )  
---  
|  \- to document  
| _Source:_[[LuaWorld.cpp
(92)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaWorld.cpp)  
  
Void World_MassResurrection( Position position, Real radius )  
---  
|  Resurrects all resurrectable units that are inside the given area  
| _Source:_[[LuaWorld.cpp
(506)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaWorld.cpp)  
  
Boolean World_OwnsEntity( EntityID entity )  
---  
|  Returns true if the squad is owned by the world  
| _Source:_[[LuaWorld.cpp
(253)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaWorld.cpp)  
  
Boolean World_OwnsSquad( SquadID squad )  
---  
|  Returns true if the squad is owned by the world  
| _Source:_[[LuaWorld.cpp
(259)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaWorld.cpp)  
  
Boolean World_PointPointProx( Position p1, Position p2, Real prox )  
---  
|  Returns true if two world positions are in proximity to each other  
| _Source:_[[LuaWorld.cpp
(307)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaWorld.cpp)  
  
Position World_Pos( Real x, Real y, Real z )  
---  
|  Creates a new Position object.  A position object is basically a table with
an x, y, and z attribute. You can directly access the individual components in
the same way that you would access a field in a table.  
  
Example:  
\--* lua script snip  
local pos = World_Pos(2, 0, 0)  
pos.x = pos.x + 1  
print pos.x -- this will print 3  
\--* lua script snip  
  
| _Source:_[[LuaWorld.cpp
(232)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaWorld.cpp)  
  
Void World_ScatterSquadsMarker( String markerName )  
---  
|  Moves all squads around the passed in marker outside the area defined by
the marker's proximity.  Any squad inside the area will attempt to move to the
nearest location outside the area. If that's not possible, the squad will move
to a random location (but still clear the area).  
| _Source:_[[LuaWorld.cpp
(410)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaWorld.cpp)  
  
Void World_ScatterSquadsMarkerExcept( String markerName, SGroupID except )  
---  
|  Moves all squads (exception those in the 'except' sgroup) around the passed
in marker outside the area defined by the marker's proximity.  Any squad
inside the area will attempt to move to the nearest location outside the area.
If that's not possible, the squad will move to a random location (but still
clear the area).  
| _Source:_[[LuaWorld.cpp
(399)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaWorld.cpp)  
  
Void World_ScatterSquadsPosition( Position position, Real radius )  
---  
|  Moves all squads inside the area defined by the passed in position and
radius outside that area.  Any squad inside the area will attempt to move to
the nearest location outside the area. If that's not possible, the squad will
move to a random location (but still clear the area).  
| _Source:_[[LuaWorld.cpp
(392)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaWorld.cpp)  
  
Void World_ScatterSquadsPositionExcept( Position position, Real radius,
SGroupID except )  
---  
|  Moves all squads (exception those in the 'except' sgroup) inside the area
defined by the passed in position and radius outside that area.  Any squad
inside the area will attempt to move to the nearest location outside the area.
If that's not possible, the squad will move to a random location (but still
clear the area).  
| _Source:_[[LuaWorld.cpp
(314)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaWorld.cpp)  
  
Void World_SetDeadMissionStart( SGroupID squad_group )  
---  
|  \- Puts the entities into dead state if they are a reanimatable using the
anim appropriate for death before the mission start.  
| _Source:_[[LuaWorld.cpp
(535)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaWorld.cpp)  
  
Void World_SetGameOver( Void )  
---  
|  \- to document  
| _Source:_[[LuaWorld.cpp
(80)]](C:\\Projects\\Warhammer\\Src\\Game\\SimEngine/LuaExports/LuaWorld.cpp)  
  
Void World_SetPlayerLose( PlayerID player, String winconditionName )  
---  
|  Trigger a lose from a wincondition. Use empty string for SP. Sets the
player and all the members allied to player to a win state, with a reason for
winning. Sets the player to a lose state, with a reason for losing, and kills
the player  
| _Source:_[[LuaWorld.cpp
(132)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaWorld.cpp)  
  
Void World_SetTeamWin( PlayerID player, String winconditionName )  
---  
|  \- Trigger a win from a wincondition. Use empty string for SP. Sets all
other players to a lose state but does not kill all of their units. Call
World_SetPlayerLost to kill all units.  
| _Source:_[[LuaWorld.cpp
(156)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod/Simulation/LuaLibs/LuaWorld.cpp)  
  
**WXP**  
---  
**Functions**  
  
Void WXP_KillAllPlayersSpawnedSquads( )  
---  
|  Adds all squads belonging to all players into a group. Removes any from the
group that are despawned and destroys whatever is left.  Should only be used
when cleaning up, as this will destroy EVERY spawned squad in the entire game.  
| _Source:_[[WXPScarUtil.scar
(175)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
Void WXP_KillAllPlayersSpawnedSquadsExcept( String squadgroupName )  
---  
|  Adds all squads belonging to all players into a group. Removes any from the
group that are despawned or in the indicated sgroup and destroys whatever is
left.  Should only be used when cleaning up, as this will destroy EVERY
spawned squad in the entire game... except the one that you ask it not to.  
| _Source:_[[WXPScarUtil.scar
(202)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
Void WXP_OpeningNISPreset( )  
---  
|  Turns off event cues, sets the viewable space to faded out, and presets the
UI into letterbox mode  
| _Source:_[[WXPScarUtil.scar
(147)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPScarUtil.scar)  
  
Void WXP_Restrict( Integer level )  
---  
|  Applies restrictions for space marines. You should call this at the
begining of your mission for Player 1.  
| _Source:_[[WXPRestrict.scar
(113)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\Scar/WXPRestrict.scar)

