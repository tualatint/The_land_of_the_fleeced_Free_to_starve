# -*- coding: utf-8 -*-
"""
UI package
"""
from .display import (
    draw_game,
    draw_ending_screen,
    draw_death_lecture,
    draw_header,
    draw_status_bar,
    draw_character_info,
    draw_actions_menu,
    draw_message_log,
    draw_footer,
    get_scene_decoration,
)
from .character_select import draw_character_select
from .animations import (
    loading_animation,
    typewriter_effect,
    fade_in,
    fade_out,
    shake_text,
    progress_bar,
    character_select_animation,
    ending_transition,
    daily_transition,
    event_trigger_animation,
    achievement_unlock_animation,
    death_animation,
    freedom_index_animation,
)

__all__ = [
    "draw_game",
    "draw_character_select",
    "draw_ending_screen",
    "draw_death_lecture",
    "draw_header",
    "draw_status_bar",
    "draw_character_info",
    "draw_actions_menu",
    "draw_message_log",
    "draw_footer",
    "get_scene_decoration",
    "loading_animation",
    "typewriter_effect",
    "fade_in",
    "fade_out",
    "shake_text",
    "progress_bar",
    "character_select_animation",
    "ending_transition",
    "daily_transition",
    "event_trigger_animation",
    "achievement_unlock_animation",
    "death_animation",
    "freedom_index_animation",
]
