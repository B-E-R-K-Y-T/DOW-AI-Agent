# Scripting

Scripting in SCAR relies on many conventions to keep scripts useable for a
wide range of users. Amongst some of the conventions are high level elements
like file structure and organization and very low level conventions like
ensuring you name things in a similar manner for consistency across multiple
scripts.

To maintain usability, the action content of *.scar files (the part of the
script that makes 'things' happen in the game world) is broken down into two
basic components; functions and Rules.

## Lua

We use Lua as our scripting language.

**LUA homepage** \- <http://lua-users.org/wiki/>

## Functions

A function is a predefined action that can be called in a script. They can
either set values within the game or return information about the game. Then
can be used in conjunction with Lua arguments to create script logic. Scardoc
forms the library of functions from which Rules can be composed. If the a
desired function does not reside in Scardoc, chances are, it can not be
performed via script in game.

For clarity, functions are often given prefixes to help identify what kind of
action they are meant to perform. Some examples:

· Cmd_ - a command function

· Cpu_ - an AI function

· SGroup_ - an squad group function

· Util_ - a utility function designed to facilitate a set of sub functions

## Rules

A Rule is simply a user-defined function that, once "added", is then evaluated
by the game every interval. The Rule is added by using the Rule_Add( "name of
Rule" ) function, and passing in the name of the Rule that you wish to add.
The interval that the Rule is evaluated at can either be the default (every
frame) or can be set (every x seconds), using the Rule_AddInterval function in
place of the Rule_Add. The interval can be defined on a per-Rule basis,
allowing you to specify a different interval for every Rule that you have.

For example, if we wanted a Rule that printed out "Hello world!" to the
console every frame, we would have something along the lines of:

    
    
    -- add the Rule_HelloWorld to the queue of Rules being evaluated
    -- here the Rule_HelloWorld function is defined, in the LUA standard
    Rule_Add( Rule_HelloWorld )
    
    function Rule_HelloWorld()
      print( "Hello world!" )
    end

This will then print the words "Hello world!" to the console every frame.

Once a Rule has been added, every interval the contents of that Rule will be
executed by the game. If the first statement in a Rule is a conditional, such
as an _if_ statement, this will ensure that the Rule is only executed once the
conditions are met.

Lets use a conditional statement to print the words "Hello World!" only when
the player is of the race Eldar.

    
    
    Rule_Add( Rule_HelloWorld )
    
    function Rule_HelloWorld()
      -- use the Player_GetRace function to determine if player 0 is Hiigaran
      if ( Player_GetRace( 0 ) == "elder_race" ) then
        print( "Hello world!" )
        Rule_Remove( Rule_HelloWorld )
      end
    end

Notice the call that's being made to Rule_Remove. This removes the Rule from
the queue, meaning that it will not be evaluated on the next interval. If you
don't remove the Rule after it has been used, it will continue to be evaluated
every specified interval. By adding the Rule_Remove, we ensure that this Rule
will only be executed once whenever it's conditional statement is met.

A Rule can be removed at any stage during your script, but it will not be
completely removed until the next Interval. So if you remove a Rule in the
middle of the Rule, the remaining calls of that Rule will still be executed in
this Interval.

This looks good, but what happens if the player's ID isn't 0, or perhaps there
are multiple players and we want to check each one? We can wrap our
conditional statement in a _for_ loop, which will then go through every player
in the game and check to see if they are Eldar or not.

    
    
    Rule_Add( Rule_HelloWorld )
    
    function Rule_HelloWorld()
      -- we use the for loop, an functionality provided by Lua
      for i=1,Universe_PlayerCount() do
        if ( Player_GetRace( i ) == "elder_race" ) then
          print( "Hello world!" )
        end
        -- once all players are checked, remove this rule
        if ( i == Universe_PlayerCount() ) then
          Rule_Remove( Rule_HelloWorld )
        end
      end
    end

In this Rule, the _for_ loop checks every player in the game to see if they
are Eldar, printing "Hello World!" if they are. When the loop iterator (i) is
equal to the number of players, the Rule is removed.

See how quickly a very simple Rule can turn into a very useful one? This is
the inherent power of SCAR. At its most basic level, it can be quite
functional. However by applying some more advanced scripting techniques, it
will quickly become a powerful and versatile tool.

As you can see, a Rule is simply a function. The only thing that makes it a
Rule is we append it with Rule_ (this is simply a naming convention employed
for clarity) and the fact that it is "added" to the list of Rules being
evaluated as opposed to called directly from the script. This means that you
can also create simple functions inside your script to enable you to perform
repetitive functions, instead of needing to have dozens of Rules all
performing the same function.

Here is another example:

    
    
    --here we're going to add the rule in every 30 seconds Rule_AddInterval( Rule_GivePlayerMoney, 30 )
    function Rule_GivePlayerMoney( )
    
      --this checks to see how much requisition the indicated player has 
    
      if Player_GetResource(playerID, RT_Requisition) < 1000 then
    
        Player_AddResource(playerID, RT_Requisition, 500)
    
      else
        Rule_Remove(Rule_GivePlayerMoney )
    
      end
    end

This example, if implemented, would check every 30 seconds to see how much
Requisition the indicated player had. If the amount is less than 1000 units it
will add 500 more on. If the player has more than 1000 Requisition points, the
Rule will remove itself.

*NOTE - By creating an 'autoexec.lua' file in your Warhammer\Root directory and inserting the command line [ dofile("Dev/ScarDebugBindings.lua") ] you can call up the SCAR Rule Profiler in-game by using the hot-key CTRL + P.

## Concepts

### Entity, Entity Blueprint, Squad, Squad Blueprint

  * An **Entity** represents a single unit or building: player 1's hq
  * An **Entity Blueprint** represents the type of an Entity: space marines hq
  * A **Squad** is a group of 1 or more Entity working together, usually anything that moves. Entities within a squad can not be ordered individually.
  * A **Squad Blueprint** represents the type of a Squad: space marines tactical bolter squad.

### Commonly Used Game Terms

The following is a selection of terms, strings, and variables that are
frequently requested by and referred to in SCAR files.

  * **player ID** \- the variable defined at the start of a script by **_Setup_Player( index, "player_name", "race name", team)_**
  * **entity or entity blueprint -** A string value defining an entity. *NOTE - the term _entity_ is used to describe both the element the comprises the base unit of any in-game object AND used to describe structures and other static world elements.  
*_Sorry for any confusion, the context will usually determine the appropriate meaning of a reference to Entity_
  * **squad or squad blueprint** \- A string value created by the Attribute Editor that defines a type of squad, such as [ "space_marine_squad_tactical" ]. *NOTE - for purposes of function, even a single 'unit' like a tank is still defined as a _squad_. Example:
  * **egroup name** \- A string value associated with an Entity Group, [ "eg_playerbase" ] . This must be defined via the Mission Editor or a SCAR function like _EGroup_CreateIfNotFound( )_. An _Entity Group_ is any grouping of tech tree buildings or world objects. Squads assigned to egroups will automatically be filtered out.
  * **egroup ID** \- The underlying ID value that the egroup name is associated with. Sometimes this is requested instead of the string name. Use the function _EGroup_FromName( )_ to derive an ID when one isn't known.
  * **sgroup name** \- A string value associated with a Squad Group, [ "sg_playerarmy" ] . This must be defined via the Mission Editor or a SCAR function like _Util_CreateSquadsAtPosition( )_. A _Squad Group_ is any grouping of squads. Entities assigned to sgroups will automatically be filtered out.
  * **sgroup ID** \- The underlying ID value that the sgroup name is associated with. Sometimes this is requested instead of the string name. Use the function _SGroup_FromName( )_ to derive an ID when one isn't known.
  * **weapon or weapon blueprint** \- A string name associated with an Attribute Editor defined weapon type, [ "space_marine_flamer_tactical" ]. For squads this information can be found in Scardoc but for a complete list look in Dawn of War\W40K\Data\Attrib\Weapon
  * **race name -** A string name associated with an Attribute Editor defined race types. Found in Dawn of War\W40K\Data\Attrib\RaceBPs.
  * **research name** \- A string name associated with an Attribute Editor defined research type. Found in Dawn of War\W40K\Data\Attrib\Research
  * **addon name** \- A string name associated with an Attribute Editor defined building addition type. Found in Dawn of War\W40K\Data\Attrib\Addons
  * **ability name -** A string name associated with an Attribute Editor defined entity ability type. Found in Dawn of War\W40K\Data\Attrib\Abilities
  * **marker name -** A string name associated with a Mission Editor created position marker. In some instances a _Marker Type_ is also requested, for which refer to the ME and what kind of marker you placed. In most instances the type is simply [ "basic_marker" ]
  * **marker ID** \- The underlying ID value that the marker name refers to. Use Marker_FromName( ) to derive an ID when one is not known.
  * **position** \- A Lua table that is looking for something of the structure [ { x = 0, y = 0, z = 0} ]. This example would define a point at the center of the map. The function Util_ScarPos( ) can be used to provide the appropriate format to a desired point.

## Special Scar Commands

### Scar_AddInit( LuaFunction func )

### Scar_RemoveInit( LuaFunction func )

## Conventions

· -- comment  
· --[[ Block Comment ]]  
· -------------------------------------------------  
· --[[ BLOCKS OF CODE ]]  
· -------------------------------------------------  
· Function_Name - Start function and function name words capitalized.  
· Rule_RuleName - Start game rules functions with "Rule_"  
· sg_sgroupname - Start SGroups with "sg_"  
· eg_egroupname - Start EGroups with "eg_"  
· mkr_markername - Start Marker Names with "mkr_"  
· t_tablename - Start Tables with "t_"  
· g_variablename - Start global variables with "g_" Create these at the top of
the file and not in your functions.  
· png_pingname - Start ping names with "png_"  
· **local** variablename - The "local" tag means this variable can only be
used in the current function  
· Use **true** and **false** instead of **1** and **0**

