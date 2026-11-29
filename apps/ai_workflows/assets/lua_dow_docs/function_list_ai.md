Function List

**AIResource**  
---  
**Functions**  
  
void DesignerLock( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(111)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long GetID( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(97)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long GetType( Void )  
---  
|  Resource types:  
AI_Base  
AI_Squad  
AI_Building  
AI_StrategicPoint  
  
| _Source:_[[LuaAI.cpp
(107)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsLocked( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(109)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsValid( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(99)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void Lock( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(113)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void Unlock( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(115)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
**AIStats**  
---  
**Functions**  
  
unsigned long GetAbilityID( const char* name )  
---  
|  
| _Source:_[[LuaAI.cpp
(1070)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long GetAddOnID( const char* name )  
---  
|  
| _Source:_[[LuaAI.cpp
(1074)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
const char* GetAddOnName( unsigned long addon_id )  
---  
|  
| _Source:_[[LuaAI.cpp
(1072)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long GetBuildingID( const char* name )  
---  
|  
| _Source:_[[LuaAI.cpp
(1064)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
const char* GetBuildingName( unsigned long sbpid )  
---  
|  
| _Source:_[[LuaAI.cpp
(1062)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
PlayerStatsAI::iterator GetPlayerStats( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(1054)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
PlayerStatsAI* GetPlayerStatsFromID( unsigned long player_id )  
---  
|  
| _Source:_[[LuaAI.cpp
(1056)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long GetResearchID( const char* name )  
---  
|  
| _Source:_[[LuaAI.cpp
(1068)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
const char* GetResearchName( unsigned long research_id )  
---  
|  
| _Source:_[[LuaAI.cpp
(1066)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long GetSquadID( const char* name )  
---  
|  
| _Source:_[[LuaAI.cpp
(1060)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
const char* GetSquadName( unsigned long sbpid )  
---  
|  
| _Source:_[[LuaAI.cpp
(1058)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
UnitStatsAI::iterator GetUnitStats( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(1052)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
const UnitStatsAI* GetUnitStatsFromBPID( unsigned long bpid )  
---  
|  
| _Source:_[[LuaAI.cpp
(1050)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool LoadUnitStats( const object stats_table )  
---  
|  
| _Source:_[[LuaAI.cpp
(1048)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void Update( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(1046)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
**BaseAI**  
---  
**Functions**  
  
const char *GetBaseName( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(535)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool CanBeRepaired( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(569)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool CanDoAbility( unsigned long ability_id )  
---  
|  
| _Source:_[[LuaAI.cpp
(581)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool CanTunnel( const Entity *to, bool cancel )  
---  
|  
| _Source:_[[LuaAI.cpp
(576)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool CanUnload( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(572)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void DoSpecialAbility( unsigned long ability_id )  
---  
|  
| _Source:_[[LuaAI.cpp
(561)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void DoSpecialAbilityEntity( unsigned long ability_id, Entity* squad )  
---  
|  
| _Source:_[[LuaAI.cpp
(567)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void DoSpecialAbilityPos( unsigned long ability_id, const Vector3f pos )  
---  
|  
| _Source:_[[LuaAI.cpp
(563)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void DoSpecialAbilitySquad( unsigned long ability_id, const Squad* squad )  
---  
|  
| _Source:_[[LuaAI.cpp
(565)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void DoTunnel( const Entity *to, bool cancel )  
---  
|  
| _Source:_[[LuaAI.cpp
(578)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void DoUnload( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(574)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
float GetAbilityRadius( unsigned long ability_id )  
---  
|  
| _Source:_[[LuaAI.cpp
(557)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
float GetAbilityRange( unsigned long ability_id )  
---  
|  
| _Source:_[[LuaAI.cpp
(555)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long GetBlueprintID( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(517)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
const Entity* GetEntity( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(541)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
float GetHealthPercentage( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(537)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
Vector3f GetPosition( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(523)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
float GetRadius( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(525)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
Tactic* GetTactic( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(539)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
float GetThreatRating( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(521)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool HasAddOn( unsigned long addon_id )  
---  
|  
| _Source:_[[LuaAI.cpp
(519)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool HasGuns( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(533)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsAttacking( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(549)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsConstructionDone( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(527)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsControlStructure( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(531)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsInCombat( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(545)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsInfiltrating( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(543)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsListeningPost( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(529)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsUnderAttack( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(547)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsUsingAbility( unsigned long ability_id )  
---  
|  
| _Source:_[[LuaAI.cpp
(559)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsValid( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(515)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void Set( ResourceType rt, float val )  
---  
|  
| _Source:_[[LuaAI.cpp
(586)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
float Set( ResourceType rt )  
---  
|  
| _Source:_[[LuaAI.cpp
(588)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool WasAttackedSince( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(553)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool WasRecentlyHurt( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(551)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
**BuildChannelAI**  
---  
**Functions**  
  
void BuildAddOn( unsigned long id )  
---  
|  
| _Source:_[[LuaAI.cpp
(706)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void BuildResearch( unsigned long id )  
---  
|  
| _Source:_[[LuaAI.cpp
(704)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void BuildSquad( unsigned long id )  
---  
|  
| _Source:_[[LuaAI.cpp
(685)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
BuildChannelAI.CanBuildResult CanAddToQueue( ItemType type, unsigned long
index )  
---  
|  
| _Source:_[[LuaAI.cpp
(700)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool CanDeepStrike( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(710)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool CanOnlyDeepStrikeToEntity( Void )  
---  
|  summoning can only happen on an entity  
| _Source:_[[LuaAI.cpp
(713)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool ConstructionDone( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(702)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void DoDeepStrikeToPos( const Math::Vector3f pos )  
---  
|  
| _Source:_[[LuaAI.cpp
(715)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void DoDeepStrikeToSquad( const Squad* squad )  
---  
|  
| _Source:_[[LuaAI.cpp
(717)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long GetBlueprintID( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(679)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
const Entity* GetEntity( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(681)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
ResourceAmount GetItemCostAt( ItemType type, unsigned long index )  
---  
|  
| _Source:_[[LuaAI.cpp
(696)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long GetItemIDAt( ItemType type, unsigned long index )  
---  
|  
| _Source:_[[LuaAI.cpp
(692)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long GetItemIndexFromID( ItemType type, unsigned long id )  
---  
|  
| _Source:_[[LuaAI.cpp
(694)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
const char* GetItemNameAt( ItemType type, unsigned long index )  
---  
|  
| _Source:_[[LuaAI.cpp
(690)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
size_t GetItemRequiredTicksAt( ItemType type, unsigned long index )  
---  
|  
| _Source:_[[LuaAI.cpp
(698)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
size_t GetNumberOfItems( ItemType type )  
---  
|  
| _Source:_[[LuaAI.cpp
(683)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsBuilding( Void )  
---  
|  returns the id of the thing we're building, or zero if none  
| _Source:_[[LuaAI.cpp
(688)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void SetRallyPoint( Vector3f pos )  
---  
|  
| _Source:_[[LuaAI.cpp
(708)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
**BuildManager**  
---  
**Functions**  
  
bool CanBuildSquad( unsigned long sbpid )  
---  
|  
| _Source:_[[LuaAI.cpp
(906)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void CancelBuilding( unsigned long entity_id )  
---  
|  
| _Source:_[[LuaAI.cpp
(943)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void ClearSquadLimits( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(912)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long FindAnyUnfinishedBuildings( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(941)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
const Entity* FindUnfinishedBuilding( unsigned long ebpid )  
---  
|  
| _Source:_[[LuaAI.cpp
(939)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long GetBuildableBuildingAt( unsigned long index )  
---  
|  returns the ID of a building  
| _Source:_[[LuaAI.cpp
(931)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
const BuildChannelAI::iterator GetBuildChannelAIs( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(945)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
BuildChannelAI GetBuildChannelFromID( unsigned long id )  
---  
|  
| _Source:_[[LuaAI.cpp
(914)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
size_t GetNumBuildableBuildings( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(928)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long GetNumSquadsWithBPID( unsigned long sbpid )  
---  
|  
| _Source:_[[LuaAI.cpp
(933)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long GetSquadCapCurrentMax( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(920)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long GetSquadCapLeft( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(918)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long GetSquadCapTotalMax( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(924)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
int GetSquadLimit( unsigned long sbpid )  
---  
|  
| _Source:_[[LuaAI.cpp
(910)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long GetSupportCapCurrentMax( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(922)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long GetSupportCapLeft( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(916)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long GetSupportCapTotalMax( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(926)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
BuildChannelAI::iterator GetUnlockedBuildChannelAIs( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(947)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsGarrisonBuilding( unsigned long ebpid )  
---  
|  
| _Source:_[[LuaAI.cpp
(935)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsPowerGenerator( unsigned long ebpid )  
---  
|  
| _Source:_[[LuaAI.cpp
(937)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void SetSquadLimit( const char* squad_name, int num )  
---  
|  
| _Source:_[[LuaAI.cpp
(908)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void Update( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(904)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
**CpuBuildType**  
---  
**Functions**  
  
unsigned long btype( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(801)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void CpuBuildType( Void )  
---  
|  Constructor  
| _Source:_[[LuaAI.cpp
(799)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long name( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(803)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long prereq_fulfilled( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(805)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
**CpuPlayer**  
---  
**Functions**  
  
bool DoUpdate( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(977)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void Enable( bool enable )  
---  
|  
| _Source:_[[LuaAI.cpp
(953)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
BaseAI* FindFirstBaseEnemy( const Math::Vector3f from, float tolerance,
unsigned long count )  
---  
|  
| _Source:_[[LuaAI.cpp
(999)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
SquadAI* FindFirstCommanderEnemy( const Math::Vector3f from, float tolerance,
unsigned long count )  
---  
|  
| _Source:_[[LuaAI.cpp
(995)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
SquadAI* FindFirstEnemy( const Math::Vector3f from, float tolerance, unsigned
long count )  
---  
|  
| _Source:_[[LuaAI.cpp
(989)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
SquadAI* FindFirstHurtSquad( const Math::Vector3f from, float tolerance )  
---  
|  
| _Source:_[[LuaAI.cpp
(983)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
SquadAI* FindFirstInfantryEnemy( const Math::Vector3f from, float tolerance,
unsigned long count )  
---  
|  
| _Source:_[[LuaAI.cpp
(993)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
SquadAI* FindFirstInfiltratedEnemy( const Math::Vector3f from, float
tolerance, unsigned long count )  
---  
|  
| _Source:_[[LuaAI.cpp
(997)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
SquadAI* FindFirstSquadInCombat( const Math::Vector3f from, float tolerance )  
---  
|  
| _Source:_[[LuaAI.cpp
(985)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
SquadAI* FindFirstVehicleEnemy( const Math::Vector3f from, float tolerance,
unsigned long count )  
---  
|  
| _Source:_[[LuaAI.cpp
(991)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
SquadAI* FindMaxCostSquad( const Math::Vector3f from, float tolerance )  
---  
|  
| _Source:_[[LuaAI.cpp
(987)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
BuildManager* GetBuildManager( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(959)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
AIDifficultyLevel GetDifficultyLevel( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(981)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
long GetGameTime( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(969)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
MilitaryManager* GetMilitaryManager( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(961)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned int GetPlayerRace( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(955)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
PlayerStatsAI* GetPlayerStats( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(967)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned int GetPlayerTeam( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(957)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
ResourceManager* GetResourceManager( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(963)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
Math::Vector3f GetStartingPosition( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(979)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
AIStats* GetStats( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(965)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
CpuTerrainAnalyzer* GetTerrainAnalyzer( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(973)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool HasUsableBodies( const Math::Vector3f from, float tolerance, unsigned
long count )  
---  
|  
| _Source:_[[LuaAI.cpp
(1001)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsResearchComplete( const char* research_name )  
---  
|  
| _Source:_[[LuaAI.cpp
(971)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void NetSay( unsigned int localized_id )  
---  
|  
| _Source:_[[LuaAI.cpp
(975)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
**CpuPrerequisites**  
---  
**Functions**  
  
void CpuPrerequisites( CpuPlayer* player, const char* filename,  BuildType )  
---  
|  Constructor  
| _Source:_[[LuaAI.cpp
(812)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long GetNumUnfulfilledPrerequisites( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(819)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
CpuBuildType::iterator GetUnfulfilledPrerequisites( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(814)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool PrerequisitesFulfilled( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(817)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool UnfulfilledOwnership( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(821)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool UnfulfilledOwnership( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(823)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
**CpuTerrainAnalyzer**  
---  
**Functions**  
  
bool FindClosestFreePosition( unsigned long building_id, const Math::Vector2f
wantedPosition, const Math::Vector3f furthest_enemy, Math::Vector3f
bestPosition )  
---  
|  
| _Source:_[[LuaAI.cpp
(1080)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
MarkerIDs::iterator GetChokepointMarkerIDs( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(1086)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long GetClosestChokepointID( const Math::Vector3f pos )  
---  
|  returns the id of the closest chokepoint -- 0 if no chokepoints are
available  
| _Source:_[[LuaAI.cpp
(1089)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long GetMajorityClassType( Math::Vector3f pos, float tolerance )  
---  
|  
| _Source:_[[LuaAI.cpp
(1101)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
Vector3f GetMarkerPositionByID( unsigned int marker_id )  
---  
|  
| _Source:_[[LuaAI.cpp
(1082)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
float GetMarkerProximityByID( unsigned int marker_id )  
---  
|  
| _Source:_[[LuaAI.cpp
(1084)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
float GetPathingDistance( const Math::Vector3f start_pos, const Math::Vector3f
end_pos )  
---  
|  returns negative value if can't find a path  
| _Source:_[[LuaAI.cpp
(1099)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void GetSafePointBeforeDest( Math::Vector3f best_position, const
Math::Vector3f start_pos, const Math::Vector3f end_pos )  
---  
|  
| _Source:_[[LuaAI.cpp
(1094)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
float GetThreatAtPos( const Math::Vector3f pos, float radius, bool
ignore_friendly )  
---  
|  If ignore_friendly == true, then don't count negative threat  
| _Source:_[[LuaAI.cpp
(1092)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool HasThreat( const Math::Vector3f pos, float radius )  
---  
|  
| _Source:_[[LuaAI.cpp
(1105)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool HasThreatOnPath( const Math::Vector3f start_pos, const Math::Vector3f
end_pos, float tolerance )  
---  
|  
| _Source:_[[LuaAI.cpp
(1096)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool Update( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(1103)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
**Entity**  
---  
**Functions**  
  
const char *GetBlueprintName( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(220)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
size_t GetID( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(218)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
Vector3f GetPosition( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(222)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
Squad* GetSquad( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(224)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
**MilitaryManager**  
---  
**Functions**  
  
BaseAI GetBaseFromID( unsigned long id )  
---  
|  
| _Source:_[[LuaAI.cpp
(894)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
const BaseAI::iterator GetBases( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(892)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long GetNumEngineers( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(883)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
SquadAI GetSquadFromID( unsigned long id )  
---  
|  
| _Source:_[[LuaAI.cpp
(885)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
const SquadAI::iterator GetSquads( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(881)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
BaseAI::iterator GetUnlockedBases( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(898)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
SquadAI::iterator GetUnlockedSquads( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(889)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long IsBaseUnlocked( unsigned long id )  
---  
|  
| _Source:_[[LuaAI.cpp
(896)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long IsSquadUnlocked( unsigned long id )  
---  
|  
| _Source:_[[LuaAI.cpp
(887)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void Update( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(879)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
**Misc**  
---  
**Functions**  
  
CpuPlayer* AI_GetCpuPlayerFromID( Void )  
---  
|  Returns the CpuPlayer  
| _Source:_[[LuaAI.cpp
(1115)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void aiassert( bool b )  
---  
|  
| _Source:_[[LuaAI.cpp
(1125)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void aiprofile_end( CpuPlayer* player )  
---  
|  
| _Source:_[[LuaAI.cpp
(1121)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void aiprofile_start( CpuPlayer* player )  
---  
|  
| _Source:_[[LuaAI.cpp
(1118)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
**Plan**  
---  
**Functions**  
  
void Plan:__init( )  
---  
|  Ctor  
| _Source:_[[plan.ai
(22)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Plans/plan.ai)  
  
string Plan:GetName( )  
---  
|  Get the name of the plan  
| _Source:_[[plan.ai
(136)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Plans/plan.ai)  
  
string needsname, function needs Plan:GetNeeds( )  
---  
|  Get the current needs function  
| _Source:_[[plan.ai
(283)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Plans/plan.ai)  
  
float Plan:GetPriority( )  
---  
|  
| _Source:_[[plan.ai
(121)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Plans/plan.ai)  
  
string, function Plan:GetState( )  
---  
|  Get the state name and function of this plan  
| _Source:_[[plan.ai
(189)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Plans/plan.ai)  
  
string Plan:GetStatus( )  
---  
|  Get the current status of the plan  
| _Source:_[[plan.ai
(173)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Plans/plan.ai)  
  
string wantsname, function wants Plan:GetWants( )  
---  
|  Get the current wants function  
| _Source:_[[plan.ai
(298)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Plans/plan.ai)  
  
string Plan:HasResource( int id, AIResource.AI_ResourceType res_type )  
---  
|  Returns true if this plan owns a resource of id and type  Resource types:  
AI_Base  
AI_Squad  
AI_Building  
AI_StrategicPoint  
  
| _Source:_[[plan.ai
(224)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Plans/plan.ai)  
  
void Plan:InvalidState( )  
---  
|  State you go into when all else fails  
| _Source:_[[plan.ai
(352)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Plans/plan.ai)  
  
bool Plan:IsComplete( )  
---  
|  Returns true if this plan is ready to be deleted  
| _Source:_[[plan.ai
(268)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Plans/plan.ai)  
  
void Plan:LockResource( Resource resource )  
---  
|  Lock the resource (take ownership)  
| _Source:_[[plan.ai
(144)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Plans/plan.ai)  
  
void Plan:Needs( )  
---  
|  Grab your needs  
| _Source:_[[plan.ai
(316)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Plans/plan.ai)  
  
void Plan:NeedsFulfilled( )  
---  
|  Use this need function when you don't need anything  
| _Source:_[[plan.ai
(359)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Plans/plan.ai)  
  
void Plan:SetComplete( bool complete )  
---  
|  Set whether this plan is ready to be deleted  
| _Source:_[[plan.ai
(261)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Plans/plan.ai)  
  
void Plan:SetName( )  
---  
|  Set the name of the plan  
| _Source:_[[plan.ai
(129)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Plans/plan.ai)  
  
void Plan:SetNeeds( function needs )  
---  
|  Set the needs function  
| _Source:_[[plan.ai
(275)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Plans/plan.ai)  
  
void Plan:SetPriority( float priority )  
---  
|  
| _Source:_[[plan.ai
(115)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Plans/plan.ai)  
  
void Plan:SetState( string statename, function state )  
---  
|  Set the current state of the plan  
| _Source:_[[plan.ai
(180)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Plans/plan.ai)  
  
void Plan:SetStatus( )  
---  
|  Set the current status of the plan  
| _Source:_[[plan.ai
(166)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Plans/plan.ai)  
  
void Plan:SetWants( function wants )  
---  
|  Set the wants function  
| _Source:_[[plan.ai
(290)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Plans/plan.ai)  
  
void Plan:UnlockAll( )  
---  
|  Unlocks all resources this plan owns  
| _Source:_[[plan.ai
(196)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Plans/plan.ai)  
  
void Plan:UnlockResource( Resource resource )  
---  
|  Unlocks a resource that this plan has locked  
| _Source:_[[plan.ai
(239)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Plans/plan.ai)  
  
void Plan:Update( )  
---  
|  Run the current state  
| _Source:_[[plan.ai
(305)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Plans/plan.ai)  
  
void Plan:Wants( )  
---  
|  Grab your wants  
| _Source:_[[plan.ai
(334)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Plans/plan.ai)  
  
void Plan:WantsFulfilled( )  
---  
|  Use this want function when you don't want anything (preposterous!)  
| _Source:_[[plan.ai
(365)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Plans/plan.ai)  
  
**PlayerStatsAI**  
---  
**Functions**  
  
float GetArmyCost( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(781)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
float GetArmyCostAt( const Vector3 pos, float tolerance )  
---  
|  
| _Source:_[[LuaAI.cpp
(785)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
const BaseAI::iterator GetBases( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(789)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long GetMajorityClassType( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(771)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long GetNumBases( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(775)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long GetNumBasesByBPID( unsigned long ebpid, bool completed_only )  
---  
|  
| _Source:_[[LuaAI.cpp
(787)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long GetNumSquads( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(777)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long GetNumSquadsByBPID( unsigned long bpid )  
---  
|  
| _Source:_[[LuaAI.cpp
(779)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long GetPlayerID( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(759)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long GetPlayerRace( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(765)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
const char* GetPlayerRaceName( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(763)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long GetPlayerTeam( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(761)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
const SquadAI::iterator GetSquads( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(791)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
Math::Vector3f GetStartingPosition( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(773)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
float GetTotalClassRating( unsigned long unit_class )  
---  
|  
| _Source:_[[LuaAI.cpp
(769)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
float GetTotalEffectivenessRating( unsigned long unit_class )  
---  
|  
| _Source:_[[LuaAI.cpp
(767)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsEnemy( PlayerStatsAI* player )  
---  
|  
| _Source:_[[LuaAI.cpp
(783)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsPlayerDead( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(757)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
**ResourceManager**  
---  
**Functions**  
  
StrategicPointAI* FindFirstStrategicPoint( const Math::Vector3f from, float
range )  
---  
|  
| _Source:_[[LuaAI.cpp
(865)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
size_t GetNumOwnedPowerGenerators( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(861)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
size_t GetNumOwnedStrategicObjectives( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(859)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
size_t GetNumOwnedStrategicPoints( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(857)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
ResourceAmount GetResourceAmount( Void )  
---  
|  Returns the amount of resources this player has  
| _Source:_[[LuaAI.cpp
(849)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
ResourceAmount GetResourceRate( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(851)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
const SlagHeaps::iterator GetSlagHeaps( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(867)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
const StrategicPointAI::iterator GetStrategicPointAIs( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(871)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
StrategicPointAI GetStrategicPointFromID( unsigned long id )  
---  
|  
| _Source:_[[LuaAI.cpp
(869)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
size_t GetTotalNumStrategicObjectives( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(855)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
size_t GetTotalNumStrategicPoints( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(853)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
StrategicPointAI::iterator GetUnlockedStrategicPointAIs( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(873)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
StrategicPointAI* SearchForFlagToDisown( const SquadAI* squad, float
tolerance_sqr )  
---  
|  
| _Source:_[[LuaAI.cpp
(863)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void Update( ItemType type, unsigned long index )  
---  
|  Updates the resource knowledge base  
| _Source:_[[LuaAI.cpp
(844)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void UpdateFreeSlagHeaps( unsigned long bigger_gen_bpid )  
---  
|  
| _Source:_[[LuaAI.cpp
(846)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
**SigmaPlayer**  
---  
**Functions**  
  
size_t GetRace( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(230)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
**Squad**  
---  
**Functions**  
  
const char *GetBlueprintName( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(206)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
EntityGroup::iterator GetEntities( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(210)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
size_t GetID( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(204)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
Vector3f GetPosition( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(208)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
float GetTightPackedSize( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(212)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
**SquadAI**  
---  
**Functions**  
  
bool CanAttachTo( SquadAI* squad_ai )  
---  
|  
| _Source:_[[LuaAI.cpp
(385)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool CanBeRepaired( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(312)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
SquadAI.CanBuildResult CanBuild( unsigned long ebpid )  
---  
|  returns a SquadAI.CanBuildResult enum -- CANBUILD_Ok if the squad can build
it  
| _Source:_[[LuaAI.cpp
(396)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool CanBuildAt( unsigned long ebpid, Vector3f pos )  
---  
|  returns true if this building can be built at that location  
| _Source:_[[LuaAI.cpp
(399)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool CanCapture( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(300)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool CanDirectSpawn( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(306)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool CanDoAbility( unsigned long ability_id )  
---  
|  
| _Source:_[[LuaAI.cpp
(391)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool CanEntrench( bool fortify )  
---  
|  
| _Source:_[[LuaAI.cpp
(304)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool CanHarvest( bool on )  
---  
|  
| _Source:_[[LuaAI.cpp
(302)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool CanJump( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(389)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool CanJumpToPosition( Math::Vector3f pos )  
---  
|  
| _Source:_[[LuaAI.cpp
(387)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool CanMeleeDance( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(308)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool CanPossess( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(393)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool CanReceiveAttachment( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(377)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool CanReinforce( bool leader, int leaderIndex )  
---  
|  returns true if this squad can reinforce, or can have a leader  
| _Source:_[[LuaAI.cpp
(402)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool CanRepair( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(310)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool CanSummon( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(298)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool CanUnload( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(372)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void DoAttachSquad( SquadAI* attach_to )  
---  
|  
| _Source:_[[LuaAI.cpp
(361)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void DoAttackMove( const Vector3f pos )  
---  
|  
| _Source:_[[LuaAI.cpp
(340)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool DoBestUpgrade( unsigned long enemy_unit_class )  
---  
|  do the best upgrade I can given this enemy unit class -- returns false if
no upgrades available  
| _Source:_[[LuaAI.cpp
(354)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void DoBuildBuilding( unsigned long ebpid, Vector3f pos )  
---  
|  
| _Source:_[[LuaAI.cpp
(449)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void DoCapture( const Entity* strategic_point )  
---  
|  
| _Source:_[[LuaAI.cpp
(322)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void DoDefault( const Entity* entity )  
---  
|  
| _Source:_[[LuaAI.cpp
(326)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void DoDetachSquad( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(359)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void DoDirectSpawn( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(316)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void DoEntrench( bool fortify )  
---  
|  
| _Source:_[[LuaAI.cpp
(314)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void DoFinishBuilding( const Entity* building )  
---  
|  
| _Source:_[[LuaAI.cpp
(328)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void DoHarvest( bool seton )  
---  
|  
| _Source:_[[LuaAI.cpp
(320)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void DoJump( Math::Vector3f pos )  
---  
|  
| _Source:_[[LuaAI.cpp
(369)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void DoMeleeDance( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(318)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void DoMove( const Vector3f pos )  
---  
|  
| _Source:_[[LuaAI.cpp
(336)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool DoMoveToClosestCover( float tolerance )  
---  
|  returns false if cover is further away than tolerance  
| _Source:_[[LuaAI.cpp
(351)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void DoMoveToClosestSafePoint( Math::Vector3f best_position )  
---  
|  fills in best_position to be the position of the closest safe point  
| _Source:_[[LuaAI.cpp
(357)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void DoPossess( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(324)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void DoReinforce( bool leader, int leaderIndex )  
---  
|  
| _Source:_[[LuaAI.cpp
(334)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void DoRepairBase( const BaseAI *base_ai )  
---  
|  
| _Source:_[[LuaAI.cpp
(332)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void DoRepairSquad( const SquadAI *squad_ai )  
---  
|  
| _Source:_[[LuaAI.cpp
(330)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void DoSetDefaultMeleeStance( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(367)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void DoSetMeleeStance( StanceTypeMelee stance )  
---  
|  
| _Source:_[[LuaAI.cpp
(365)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void DoSetStance( StanceType stance )  
---  
|  
| _Source:_[[LuaAI.cpp
(363)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void DoSpecialAbility( unsigned long ability_id )  
---  
|  
| _Source:_[[LuaAI.cpp
(342)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void DoSpecialAbilityEntity( unsigned long ability_id, Entity* squad )  
---  
|  
| _Source:_[[LuaAI.cpp
(348)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void DoSpecialAbilityPos( unsigned long ability_id, const Vector3f pos )  
---  
|  
| _Source:_[[LuaAI.cpp
(344)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void DoSpecialAbilitySquad( unsigned long ability_id, const Squad* squad )  
---  
|  
| _Source:_[[LuaAI.cpp
(346)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void DoStop( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(338)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void DoUnload( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(374)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
float GetAbilityRadius( unsigned long ability_id )  
---  
|  
| _Source:_[[LuaAI.cpp
(415)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
float GetAbilityRange( unsigned long ability_id )  
---  
|  
| _Source:_[[LuaAI.cpp
(413)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
float GetAttachedHealthPercentage( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(383)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long GetBlueprintID( Void )  
---  
|  returns the blueprint id for the squad (not the squad id)  
| _Source:_[[LuaAI.cpp
(276)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void unsigned long GetBuildingEntityID( Void )  
---  
|  returns the entity id of the structure we're building  
| _Source:_[[LuaAI.cpp
(452)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
const EntityGroup::iterator GetEntities( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(284)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
float GetHealthPercentage( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(419)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
float GetJumpDistance( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(409)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
size_t GetLeaderCount( int leaderIndex )  
---  
|  
| _Source:_[[LuaAI.cpp
(406)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
size_t GetMaxLeaderCount( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(404)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long GetMaxTroopers( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(290)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
StanceTypeMelee GetMeleeStance( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(296)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
float GetMoralePercentage( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(417)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long GetNumTroopers( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(288)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
Vector3f GetPosition( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(411)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
float GetProRatedCost( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(292)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
const Squad* GetSquad( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(280)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
const char* GetSquadName( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(282)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
StanceType GetStance( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(294)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
const char* GetStateName( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(286)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
const UnitStatsAI* GetStats( Void )  
---  
|  NOTE: may return nil  
| _Source:_[[LuaAI.cpp
(473)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
Tactic* GetTactic( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(278)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool GetTargetPos( Math::Vector3f out )  
---  
|  
| _Source:_[[LuaAI.cpp
(421)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool HasLeader( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(423)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool HasSetupTime( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(427)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool HasSquadAttached( const char* squad_name )  
---  
|  
| _Source:_[[LuaAI.cpp
(379)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool HasUpgradableTrooper( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(425)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsAttached( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(381)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsAttacking( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(435)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsBroken( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(443)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long IsBuilding( Void )  
---  
|  returns the id of the thing we're building, or zero if none  
| _Source:_[[LuaAI.cpp
(455)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsBuildProgressing( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(457)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsCapturing( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(447)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsDetector( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(441)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsEngineer( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(439)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsIdle( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(459)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsInCombat( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(431)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsInfiltrating( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(461)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsInStateAttackMove( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(467)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsInStateMove( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(465)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsRanged( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(445)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsReinforcing( Void )  
---  
|  covers reinforcing, building a leader and upgrading  
| _Source:_[[LuaAI.cpp
(470)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsUnderAttack( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(433)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsUsingAbility( unsigned long ability_id )  
---  
|  
| _Source:_[[LuaAI.cpp
(463)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsValid( Void )  
---  
|  returns true if the squad still exists  
| _Source:_[[LuaAI.cpp
(273)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool WasAttackedSince( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(429)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool WasRecentlyHurt( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(437)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
**StrategicPointAI**  
---  
**Functions**  
  
const char *GetStrategicPointName( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(240)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool FinishedCapturing( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(250)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
float GetCaptureProgress( Void )  
---  
|  percentage captured: [0,1]  
| _Source:_[[LuaAI.cpp
(266)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
const Entity* GetEntity( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(236)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
Vector3f GetPosition( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(238)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool HasListeningPost( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(246)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool HasWeapons( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(248)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsBeingCaptured( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(252)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsRelic( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(244)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsStrategicObjective( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(242)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsTagged( Void )  
---  
|  returns true if an engineer already tagged this flag to get close to  
| _Source:_[[LuaAI.cpp
(257)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
size_t Owner( Void )  
---  
|  returns the ID of the owner -- Zero if no owner  
| _Source:_[[LuaAI.cpp
(263)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool ShouldDisown( const Math::Vector3f from, unsigned long player_team, float
tolerance_sqr )  
---  
|  
| _Source:_[[LuaAI.cpp
(254)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void TagFlagForEngineer( bool tag )  
---  
|  tag to let engineers get close to flags that are about to be captured  
| _Source:_[[LuaAI.cpp
(260)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
**Strategy**  
---  
**Functions**  
  
void Strategy:__init( )  
---  
|  Ctor  
| _Source:_[[strategy.ai
(23)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Strategies/strategy.ai)  
  
void Strategy:AddPlan( Plan plan )  
---  
|  Adds a plan to the strategy  
| _Source:_[[strategy.ai
(171)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Strategies/strategy.ai)  
  
void Strategy:AdoptStrategy( Strategy strategy )  
---  
|  Adpot control of all the plans that the strategy is running  
| _Source:_[[strategy.ai
(85)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Strategies/strategy.ai)  
  
void Strategy:BuildPrereq( CpuPrerequisites.BuildType build_type )  
---  
|  Builds creates a plan to build a prerequisite  
| _Source:_[[strategy.ai
(269)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Strategies/strategy.ai)  
  
void Strategy:DoPlan( Plan plan )  
---  
|  Updates a plan  
| _Source:_[[strategy.ai
(192)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Strategies/strategy.ai)  
  
string Strategy:FindPlan( string plan_name, int id, Plan plan )  
---  
|  Returns the name of the plan if plan is equal to the name and id passed in
(nil otherwise)  
| _Source:_[[strategy.ai
(207)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Strategies/strategy.ai)  
  
void Strategy:ForceReleaseAll( )  
---  
|  Forces the release of all resources the strategy owns  
| _Source:_[[strategy.ai
(331)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Strategies/strategy.ai)  
  
void Strategy:ForceReleaseResource( int!id!AIResource res_type )  
---  
|  Forces the release of a resource if the strategy owns it  
| _Source:_[[strategy.ai
(344)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Strategies/strategy.ai)  
  
string Strategy:GetName( )  
---  
|  Get the name of the strategy  
| _Source:_[[strategy.ai
(111)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Strategies/strategy.ai)  
  
number Strategy:GetPlanCount( )  
---  
|  Get the number of plans this strategy  
| _Source:_[[strategy.ai
(125)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Strategies/strategy.ai)  
  
table Strategy:GetPlans( )  
---  
|  Get the plans table for this strategy  
| _Source:_[[strategy.ai
(118)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Strategies/strategy.ai)  
  
array  Strategy:GetPlansByName( string plan_name )  
---  
|  Returns an array of plans matching the given plan_name  
| _Source:_[[strategy.ai
(223)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Strategies/strategy.ai)  
  
float Strategy:GetPriority( )  
---  
|  
| _Source:_[[strategy.ai
(103)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Strategies/strategy.ai)  
  
void Strategy:IsBaseBeingAttacked( )  
---  
|  returns the base being attacked, nil if none  
| _Source:_[[strategy.ai
(53)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Strategies/strategy.ai)  
  
bool Strategy:PlanExists( Plan plan, int id )  
---  
|  Returns true if this plan already exists  
| _Source:_[[strategy.ai
(244)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Strategies/strategy.ai)  
  
void Strategy:ResetDemand( )  
---  
|  Reset all the demand tables  
| _Source:_[[strategy.ai
(68)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Strategies/strategy.ai)  
  
void Strategy:SetPriority( float priority )  
---  
|  
| _Source:_[[strategy.ai
(97)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Strategies/strategy.ai)  
  
void Strategy:TryBuild( int id )  
---  
|  Tries to build the item, or it's prerequisites (may fail)  
| _Source:_[[strategy.ai
(361)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Strategies/strategy.ai)  
  
void Strategy:Update( )  
---  
|  Update the current state of the strategy  
| _Source:_[[strategy.ai
(141)]](C:\\Projects\\Warhammer\\Root\\DXP2\\Data\\AI/Strategies/strategy.ai)  
  
**UnitStatsAI**  
---  
**Functions**  
  
unsigned long GetClass( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(614)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
float GetClassRating( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(616)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
float GetCost( ResourceAmount::ResourceType rt )  
---  
|  
| _Source:_[[LuaAI.cpp
(620)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
float GetEffectivenessRating( unsigned long unit_class )  
---  
|  
| _Source:_[[LuaAI.cpp
(618)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long GetID( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(606)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long GetSquadCapReq( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(610)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long GetSquadName( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(608)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
unsigned long GetSupportCapReq( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(612)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
long GetTicksToBuild( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(622)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
bool IsEngineer( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(624)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
**Vector2f**  
---  
**Functions**  
  
float Length( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(174)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
float LengthSquared( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(176)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
Vector2f operator-( Vector2f c )  
---  
|  
| _Source:_[[LuaAI.cpp
(172)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
Vector2f operator+( Vector2f c )  
---  
|  
| _Source:_[[LuaAI.cpp
(170)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void Vector2f( Void )  
---  
|  Constructor  
| _Source:_[[LuaAI.cpp
(165)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void Vector2f( Vector2f c )  
---  
|  Copy Constructor  
| _Source:_[[LuaAI.cpp
(168)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
float x( Void )  
---  
|  attribute (not a function)  
| _Source:_[[LuaAI.cpp
(179)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
float y( Void )  
---  
|  attribute (not a function)  
| _Source:_[[LuaAI.cpp
(182)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
**Vector3f**  
---  
**Functions**  
  
float Length( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(147)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
float LengthSquared( Void )  
---  
|  
| _Source:_[[LuaAI.cpp
(149)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
Vector3f operator-( Vector3f c )  
---  
|  
| _Source:_[[LuaAI.cpp
(145)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
Vector3f operator+( Vector3f c )  
---  
|  
| _Source:_[[LuaAI.cpp
(143)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void Vector3f( Void )  
---  
|  Constructor  
| _Source:_[[LuaAI.cpp
(135)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void Vector3f( float x, float y, float z )  
---  
|  Constructor  
| _Source:_[[LuaAI.cpp
(138)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
void Vector3f( Vector3f c )  
---  
|  Copy Constructor  
| _Source:_[[LuaAI.cpp
(141)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
float x( Void )  
---  
|  attribute (not a function)  
| _Source:_[[LuaAI.cpp
(152)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
float y( Void )  
---  
|  attribute (not a function)  
| _Source:_[[LuaAI.cpp
(155)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)  
  
float z( Void )  
---  
|  attribute (not a function)  
| _Source:_[[LuaAI.cpp
(158)]](C:\\Projects\\Warhammer\\Src\\Game\\WXPMod\\CpuPlayer/LuaAI.cpp)

