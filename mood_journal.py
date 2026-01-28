import flet as ft
import json
from datetime import datetime
from pathlib import Path

# Data file path
DATA_FILE = Path("mood_data.json")

def load_mood_data():
    """Load mood entries from JSON file"""
    if DATA_FILE.exists():
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return []

def save_mood_data(data):
    """Save mood entries to JSON file"""
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def main(page: ft.Page):
    page.title = "Mood Journal"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.padding = 0
    page.scroll = "adaptive"
    page.bgcolor = ft.Colors.GREY_50
    
    # Load existing data
    mood_entries = load_mood_data()
    
    # Selected mood state
    selected_mood = {"emoji": None}
    
    # Mood options
    moods = [
        {"emoji": "😊", "label": "Happy"},
        {"emoji": "😢", "label": "Sad"},
        {"emoji": "😠", "label": "Angry"},
        {"emoji": "😌", "label": "Calm"},
        {"emoji": "🤩", "label": "Excited"},
        {"emoji": "😰", "label": "Anxious"},
    ]
    
    # UI Components
    note_field = ft.TextField(
        label="How are you feeling? (optional)",
        multiline=True,
        min_lines=3,
        max_lines=5,
        max_length=200,
        border_color=ft.Colors.BLUE_300,
        focused_border_color=ft.Colors.BLUE_600,
        filled=True,
        bgcolor=ft.Colors.WHITE,
        border_radius=12,
        text_size=15,
    )
    
    status_text = ft.Text(
        "", 
        color=ft.Colors.GREEN, 
        size=14, 
        weight=ft.FontWeight.W_500,
        animate_opacity=300,
    )
    
    history_list = ft.Column(spacing=10, scroll="adaptive")
    
    def update_history():
        """Update the mood history display"""
        history_list.controls.clear()
        
        if not mood_entries:
            history_list.controls.append(
                ft.Container(
                    content=ft.Column([
                        ft.Icon(ft.Icons.SENTIMENT_SATISFIED_ALT, 
                               size=60, color=ft.Colors.GREY_400),
                        ft.Text("No mood entries yet", 
                               size=18, weight=ft.FontWeight.W_500, 
                               color=ft.Colors.GREY_700),
                        ft.Text("Start tracking your mood above!", 
                               size=14, color=ft.Colors.GREY_500),
                    ], horizontal_alignment=ft.CrossAxisAlignment.CENTER, spacing=10),
                    padding=40,
                    alignment=ft.Alignment.CENTER,
                )
            )
        else:
            for entry in reversed(mood_entries[-20:]):  # Show last 20 entries
                history_list.controls.append(
                    ft.Container(
                        content=ft.Row([
                            ft.Container(
                                content=ft.Text(entry["mood"], size=36),
                                width=60,
                                height=60,
                                border_radius=30,
                                bgcolor=ft.Colors.WHITE,
                                alignment=ft.Alignment.CENTER,
                            ),
                            ft.Column([
                                ft.Text(entry["note"] if entry["note"] else "No note", 
                                       size=15, weight=ft.FontWeight.W_500,
                                       color=ft.Colors.GREY_800),
                                ft.Text(f"{entry['date']} at {entry['time']}", 
                                       size=13, color=ft.Colors.GREY_500),
                            ], spacing=4, expand=True),
                        ], alignment=ft.MainAxisAlignment.START, spacing=15),
                        padding=20,
                        border_radius=16,
                        bgcolor=ft.Colors.WHITE,
                        shadow=ft.BoxShadow(
                            spread_radius=0,
                            blur_radius=8,
                            color=ft.Colors.with_opacity(0.08, ft.Colors.BLACK),
                            offset=ft.Offset(0, 2),
                        ),
                        animate=ft.Animation(300, ft.AnimationCurve.EASE_OUT),
                    )
                )
        page.update()
    
    def on_mood_click(emoji):
        """Handle mood selection"""
        selected_mood["emoji"] = emoji
        
        # Update button styles with animation
        for btn in mood_buttons.controls:
            if btn.data == emoji:
                btn.bgcolor = ft.Colors.BLUE_100
                btn.scale = 1.15
                btn.shadow = ft.BoxShadow(
                    spread_radius=1,
                    blur_radius=15,
                    color=ft.Colors.with_opacity(0.3, ft.Colors.BLUE_400),
                    offset=ft.Offset(0, 4),
                )
            else:
                btn.bgcolor = ft.Colors.WHITE
                btn.scale = 1.0
                btn.shadow = ft.BoxShadow(
                    spread_radius=0,
                    blur_radius=8,
                    color=ft.Colors.with_opacity(0.1, ft.Colors.BLACK),
                    offset=ft.Offset(0, 2),
                )
        
        status_text.value = f"Selected: {emoji}"
        status_text.color = ft.Colors.BLUE_700
        status_text.opacity = 1
        page.update()
    
    def save_entry(e):
        """Save mood entry"""
        if not selected_mood["emoji"]:
            status_text.value = "⚠️ Please select a mood first!"
            status_text.color = ft.Colors.RED_400
            status_text.opacity = 1
            page.update()
            return
        
        # Create entry
        now = datetime.now()
        entry = {
            "date": now.strftime("%Y-%m-%d"),
            "time": now.strftime("%I:%M %p"),
            "mood": selected_mood["emoji"],
            "note": note_field.value.strip()
        }
        
        # Save to list and file
        mood_entries.append(entry)
        save_mood_data(mood_entries)
        
        # Reset form
        note_field.value = ""
        selected_mood["emoji"] = None
        
        # Reset mood buttons with animation
        for btn in mood_buttons.controls:
            btn.bgcolor = ft.Colors.WHITE
            btn.scale = 1.0
            btn.shadow = ft.BoxShadow(
                spread_radius=0,
                blur_radius=8,
                color=ft.Colors.with_opacity(0.1, ft.Colors.BLACK),
                offset=ft.Offset(0, 2),
            )
        
        status_text.value = "✓ Mood saved successfully!"
        status_text.color = ft.Colors.GREEN_600
        status_text.opacity = 1
        
        # Update history
        update_history()
        page.update()
    
    # Create mood buttons
    mood_buttons = ft.Row(
        controls=[
            ft.Container(
                content=ft.Text(mood["emoji"], size=42),
                data=mood["emoji"],
                tooltip=mood["label"],
                width=80,
                height=80,
                border_radius=20,
                bgcolor=ft.Colors.WHITE,
                alignment=ft.Alignment.CENTER,
                shadow=ft.BoxShadow(
                    spread_radius=0,
                    blur_radius=8,
                    color=ft.Colors.with_opacity(0.1, ft.Colors.BLACK),
                    offset=ft.Offset(0, 2),
                ),
                on_click=lambda e, emoji=mood["emoji"]: on_mood_click(emoji),
                animate_scale=ft.Animation(200, ft.AnimationCurve.EASE_OUT),
                animate=ft.Animation(200, ft.AnimationCurve.EASE_OUT),
                ink=True,
            )
            for mood in moods
        ],
        alignment=ft.MainAxisAlignment.CENTER,
        wrap=True,
        spacing=12,
        run_spacing=12,
    )
    
    # Build UI
    page.add(
        ft.Column([
            # Header with gradient background
            ft.Container(
                content=ft.Column([
                    ft.Row([
                        ft.Icon(ft.Icons.EMOJI_EMOTIONS, size=40, color=ft.Colors.WHITE),
                        ft.Text("Mood Journal", size=36, weight=ft.FontWeight.BOLD, 
                               color=ft.Colors.WHITE),
                    ], spacing=12),
                    ft.Text("Track your daily emotions and reflect on your well-being", 
                           size=16, color=ft.Colors.WHITE70),
                ], spacing=8),
                padding=30,
                gradient=ft.LinearGradient(
                    begin=ft.Alignment.TOP_LEFT,
                    end=ft.Alignment.BOTTOM_RIGHT,
                    colors=[ft.Colors.BLUE_600, ft.Colors.PURPLE_400],
                ),
            ),
            
            # Main content
            ft.Container(
                content=ft.Column([
                    # Mood selection card
                    ft.Container(
                        content=ft.Column([
                            ft.Text("How are you feeling today?", 
                                   size=20, weight=ft.FontWeight.W_600,
                                   color=ft.Colors.GREY_800),
                            ft.Container(height=15),
                            mood_buttons,
                        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                        padding=25,
                        border_radius=20,
                        bgcolor=ft.Colors.WHITE,
                        shadow=ft.BoxShadow(
                            spread_radius=0,
                            blur_radius=20,
                            color=ft.Colors.with_opacity(0.1, ft.Colors.BLACK),
                            offset=ft.Offset(0, 4),
                        ),
                    ),
                    
                    # Note input card
                    ft.Container(
                        content=ft.Column([
                            note_field,
                            ft.Container(height=10),
                            ft.ElevatedButton(
                                "Save Mood Entry",
                                icon=ft.Icons.BOOKMARK_ADD,
                                on_click=save_entry,
                                style=ft.ButtonStyle(
                                    bgcolor={
                                        ft.ControlState.DEFAULT: ft.Colors.BLUE_600,
                                        ft.ControlState.HOVERED: ft.Colors.BLUE_700,
                                    },
                                    color=ft.Colors.WHITE,
                                    padding=18,
                                    shape=ft.RoundedRectangleBorder(radius=12),
                                    elevation=2,
                                ),
                                width=200,
                            ),
                            ft.Container(height=5),
                            status_text,
                        ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                        padding=25,
                        border_radius=20,
                        bgcolor=ft.Colors.WHITE,
                        shadow=ft.BoxShadow(
                            spread_radius=0,
                            blur_radius=20,
                            color=ft.Colors.with_opacity(0.1, ft.Colors.BLACK),
                            offset=ft.Offset(0, 4),
                        ),
                    ),
                    
                    # History section
                    ft.Container(
                        content=ft.Column([
                            ft.Row([
                                ft.Icon(ft.Icons.HISTORY, size=28, color=ft.Colors.GREY_700),
                                ft.Text("Mood History", size=24, weight=ft.FontWeight.BOLD,
                                       color=ft.Colors.GREY_800),
                            ], spacing=10),
                            ft.Container(height=15),
                            history_list,
                        ]),
                        padding=25,
                        border_radius=20,
                        bgcolor=ft.Colors.WHITE,
                        shadow=ft.BoxShadow(
                            spread_radius=0,
                            blur_radius=20,
                            color=ft.Colors.with_opacity(0.1, ft.Colors.BLACK),
                            offset=ft.Offset(0, 4),
                        ),
                    ),
                ], spacing=20),
                padding=20,
                expand=True,
            ),
        ], spacing=0, scroll="adaptive")
    )
    
    # Initial history load
    update_history()

if __name__ == "__main__":
    ft.run(main)
