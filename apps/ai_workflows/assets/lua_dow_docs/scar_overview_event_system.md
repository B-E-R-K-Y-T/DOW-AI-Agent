# Event System

## Introduction

The Event System was implemented primarily for the creation of NIS's. NIS
stands for _Non-Interactive Sequence_ , also known as a scripted in-game
cinematic. The essential element of an NIS is that certain things must happen
in a _linear order_. Unlike functions in a game script, or *.scar file, where
numerous conditions are being evaluated simultaneously, in an NIS we often
want a single or set of functions to evaluate completely before advancing on
to the next step.

Examples would be calling a camera animation or a speech event. It would be
undesirable to have all of the defined cameras for an NIS playing all at once.
For proper presentation, each camera should appear in turn allowing for the
cinematic flow.

This is the essence of the Event System; to control the flow of the functions
and keep things progressing in an ordered fashion.

## Defining an Event

Events have been offloaded from the *.scar file into the *.nis file so as to
separate the two drastically different styles of functions and make the system
more usable.

Within Dawn of War there are two main types of Events; the previously
highlighted NIS's and the Intel Events. Intel Events in Dawn of War are in-
game messages that do not take control away from the player but are still
structured in the same linear manner as NIS's, and therefore are still Events.

### Priorities

NISlets and Intel Events have different priortities when started with
Event_Start. The utility functions Util_StartNISlet and Util_StartIntel simply
call Event_Start with priorities 0 for NISlet and 1 for Intel events. In the
event system, the highest priority is given to 0.

When playing events, the following rules apply

1) If you are starting an event that has higher priority than the current
event, then the current event will be skipped.

2) If you are starting an event that has a lower or equal priority than the
current event, then the new event will be queued.

3) Events are queued based on their priorities, so higher priorities will
always play before low priorities

4) Skipping an event using Esc will only skip the current event, so if there
are more events in the queue, the esc key will have to get pressed for each of
them

This means that if you start a NISlet while an Intel event is playing, the
intel event will be skipped, and the NISlet will start; however, if you start
an Intel event while a NISlet is playing, the Intel event will be queued to
play when it gets a chance.

## The Table and the Controller

Since Events are a special type of system they are defined and structured in a
way different than any other functions in Dawn of War scripts.

### Defining an Event

At the top of the *.nis file we define an Events table. Like so:

    
    

    EVENTS = { }

*_NOTE - Tables are Lua elements that contain an array of data. For more information follow the referred to Lua links._

Each Event is actually a function that is added to the Events table as it is
defined.

    
    
    EVENTS.IE_OpeningSpeech = function( )

      CTRL.Actor_PlaySpeech( ACT.Macha, 726000 )

      CTRL.WAIT()

    end

    

*_NOTE - by prefacing the function name [ IE_OpeningSpeech ] with [ EVENTS. ] we are adding it to the table._

We then call the functions through the special Utility functions
Util_StartNIS( ) and Util_StartIntel( ) for the appropriate type of Event.

### Controller

In the above example, the prefix [ CTRL. ] is added on to two functions. The
CTRL prefix is what allows the Event to flow in a linear, step order. When a
function is called through the controller and is followed by the [ CTRL.WAIT(
) ] it means that the evaluation will not go beyond the _Wait_ point until the
preceding functions have completed their function.

    
    

    CTRL.Speech_Play( "Hello" )

    CTRL.WAIT( )

    CTRL.Event_Delay( 2 )

    CTRL.WAIT( )

    CTRL.Speech_Play( "How are you?" )

    CTRL.WAIT( )

    

This example would present a text message "Hello", then wait for two seconds
before showing "How are you?".

## Available Functions

Not every function can be called with the controller prefix. Only certain
functions have been created so that they return the appropriate "I'm done"
message that let's the CTRL.WAIT( ) know that it's ok to advance. A Fatal Scar
error will occur when an invalid function has been called with a controller
prefix, at which point the SCAR will quit evaluating.

### Some of the Available Functions

  * W40k_Letterbox( )
  * CPath_Start( )
  * CPath_CutToPath( )
  * W40k_PlaySpeech( )
  * Camera_FocusOnTargetPos( )
  * Camera_FocusOnTargetSGroup( )
  * Camera_FocusOnTargetEGroup( )
  * Camera_FocusOnTargetMarker( )
  * Anim_PlayEntityAnim( )
  * Anim_PlayEGroupAnim( )
  * Anim_PlaySquadAnim( )
  * Anim_PlaySGroupAnim( )
  * Anim_PlaySyncAnim( )

