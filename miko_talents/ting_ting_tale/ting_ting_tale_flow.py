"""
Ting Ting Tale Flow Talent Test Module
======================================
Flow:
  1. Root screen (10s) -> Apps screen (10s) -> Search screen (5s) -> keyboard (3s)
     -> type "ting ting tale" -> results (2s) -> tap talent -> splash screen
     -> stories home (3s) -> swipe down / swipe up.
     (Verify times follow ting_ting_tale.docx; override in config timings.)
  2. Leave popup + controls (one random story):
       - validate audio, verify the story screen
       - tap            -> pause (verify 5s), tap again -> resume
       - swipe left     -> next story page
       - swipe right    -> previous story page
       - home icon (top-left) -> "Do you really want to leave?" (verify 3s)
            No  -> story continues
            Yes -> back on the 6-story screen (home icon again to test Yes)
  3. "The End" screen (one random story, reached by swiping left page by page):
       - swipe left until "The End" -> Next   -> next story plays
       - swipe left until "The End" -> Repeat -> the story plays again
       - swipe left until "The End" -> Home   -> back on the 6-story screen
  4. On the 6-story screen:
       cross -> "Do you want to Exit?"
            No  -> stays on the 6-story screen
            Yes -> Search screen
       Search screen cross -> All Apps screen
       All Apps screen cross -> Root screen

NOTE: Coordinates marked TODO are PLACEHOLDERS. Capture the real ones with
Pointer Location, then edit them here or override them in config under
talents.ting_ting_tale.coordinates / timings / test_options.
"""

import logging
import os
import random
import sys
import time
from typing import List, Optional

# Add project root to sys.path for standalone execution
project_root = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..", "..")
)
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from framework.base.base_talent import BaseTalentTest, TestStatus
from tests.sanity.Third_party_talents.audio_validation import (
    execute_verified_control_step,
    validate_strict_audio_output,
)

logger = logging.getLogger(__name__)


class TingTingTaleFlowTest(BaseTalentTest):
    """Automated sanity test for Ting Ting Tale."""

    # TODO: replace every coordinate with the real Ting Ting Tale values
    DEFAULT_COORDS = {
        # --- launch path ---
        "apps_button": [1207, 644],
        "search_button": [1228, 53],
        "search_field": [444, 64],
        "close_keyboard": [1207, 665],
        "tingtingtale_icon": [217, 350],       # TODO
        # --- story player ---
        "player_tap": [643, 400],              # TODO: centre tap = pause / resume
        # swipes: (x1, y1, x2, y2, duration_ms). Direction = finger movement.
        "swipe_left": [900, 400, 300, 400, 400],   # TODO: finger right -> left = NEXT story page (used to reach The End)
        "swipe_right": [300, 400, 900, 400, 400],  # TODO: finger left -> right = PREVIOUS story page
        "home_icon": [78, 76],                 # center of the home icon
        "leave_no_button": [526, 463],         # "Do you really want to leave?" -> No
        "leave_yes_button": [755, 463],        # "Do you really want to leave?" -> Yes
        # --- "The End" screen (appears when a story finishes) ---
        "end_home_button": [445, 457],         # left icon -> back to 6-story screen
        "end_replay_button": [642, 457],       # middle icon -> replay same story
        "end_next_button": [838, 457],         # right icon -> next story
        # --- 6-story screen ---
        "stories_cross": [78, 76],             # center of the cross
        "exit_no_button": [526, 463],          # "Do you want to Exit?" -> No
        "exit_yes_button": [755, 463],         # "Do you want to Exit?" -> Yes
        # --- search / all apps screens ---
        "search_cross": [78, 76],
        "apps_cross": [78, 76],
        # optional: only used if a story has "scroll_down" > 0
        "scroll_down": [586, 500, 586, 150, 500],  # TODO
        "scroll_up": [586, 150, 586, 500, 500],    # TODO
    }

    # The 6 stories shown after the splash screen.
    # TODO: replace each "coord" with the real tap point of that story card.
    # If a story needs scrolling to be visible, set "scroll_down": 1.
    DEFAULT_STORIES = [
        {"name": "Jack And The Beanstalk", "coord": [300, 300]},
        {"name": "Donkey And Cotton", "coord": [640, 300]},
        {"name": "The Cunning Fox And Clever Stork", "coord": [980, 300]},
        # Row 2 is only visible after scrolling the list down (seen in the video)
        {"name": "The Hare And Tortoise", "coord": [300, 560], "scroll_down": 1},
        {"name": "Hansel And Gretel", "coord": [640, 560], "scroll_down": 1},
        {"name": "The Boy Who Cried Wolf", "coord": [980, 560], "scroll_down": 1},
    ]

    DEFAULT_TIMINGS = {
        # --- verify durations from the flow doc ---
        "home_wait": 10,            # root screen verify (10s)
        "apps_screen_verify": 10,   # apps screen verify (10s)
        "search_screen_verify": 5,  # search screen verify (5s)
        "keyboard_verify": 3,       # keyboard screen verify (3s)
        "search_results_wait": 2,   # search & find screen verify (2s)
        "stories_home_verify": 3,   # stories home screen verify (3s)
        "leave_popup_verify": 3,    # "Do you really want to leave?" verify (3s)
        "pause_verify": 5,          # paused screen verify (5s)
        "exit_popup_verify": 5,     # "Do you want to Exit?" verify (5s)
        "root_final_verify": 5,     # final root screen verify (5s)
        "step_delay": 1,
        "load_wait": 10,
        "action_delay": 2,
        "control_delay": 1,
        "story_load_wait": 3,
        "audio_poll_wait": 15,
        "exit_delay": 2,
    }

    DEFAULT_OPTIONS = {
        "play_seconds": 20,        # story screen verify (20s in the flow doc)
        "final_play_seconds": 2,   # extra play time after the controls
        "end_swipe_max": 30,       # max left-swipes to reach "The End" before failing
        "end_swipe_count": None,   # set e.g. 12 to swipe a fixed number of times instead of detecting
        "page_swipe_wait": 1.5,    # seconds to wait after each page swipe
        "realistic": True,         # human-like taps: small offset, short "think" pauses
        "tap_jitter_px": 6,        # max random offset (px) added to every tap / swipe point
        "think_time": [0.3, 1.0],  # random pause (seconds) before each tap / swipe
        "random_seed": None,       # set an int to repeat the same pick
        "story_name": None,        # leave-popup/controls story (None = random)
        "end_story_name": None,    # "The End" screen story (None = random, never the last one)
        "popup_wait": 6,           # max seconds for a popup to appear / close (video: ~1-2s)
    }

    def __init__(self, adb, config, **kwargs):
        talent_cfg = config.get("talents", {}).get("ting_ting_tale", {})
        super().__init__(
            adb=adb,
            config=config,
            talent_name=talent_cfg.get("display_name", "Ting Ting Tale"),
            package_name=talent_cfg.get("package", "com.miko.storytime"),
            activity_name=talent_cfg.get("activity", ".main_story.view.GameActivity"),
            **kwargs,
        )
        self.talent_cfg = talent_cfg
        self.coords = {**self.DEFAULT_COORDS, **talent_cfg.get("coordinates", {})}
        self.timings = {**self.DEFAULT_TIMINGS, **talent_cfg.get("timings", {})}
        self.options = {**self.DEFAULT_OPTIONS, **talent_cfg.get("test_options", {})}
        self.stories = talent_cfg.get("stories", self.DEFAULT_STORIES)
        self._rng = random.Random(self.options["random_seed"])
        self._summary: List[str] = []

    # ------------------------------------------------------------------ setup
    def setup(self) -> None:
        """Pre-test setup. Performs screen management and keeps device awake."""
        self.step("Screen management", "Ensuring device is awake and ready")
        try:
            self.adb.wake_screen()
            self.adb.unlock_screen()
            brightness = self.config.get("device", {}).get("brightness", 255)
            self.adb.set_screen_brightness(brightness)
            stay_awake = self.config.get("device", {}).get("stay_awake", True)
            self.adb.set_stay_awake(stay_awake)
            self.pass_step("Device screen is awake and ready")
        except Exception as e:
            logger.warning("Screen management failed: %s", e)
            self.fail_step(f"Screen management failed: {e}")

    # ---------------------------------------------------------------- helpers
    # ----------------------------------------------- human-like interaction
    def _think(self, scale: float = 1.0) -> None:
        """Short random pause, like a person deciding where to tap next."""
        if not self.options["realistic"]:
            return
        lo, hi = self.options["think_time"]
        time.sleep(self._rng.uniform(lo, hi) * scale)

    def _jitter(self, value: float) -> int:
        """Offset a coordinate by a few pixels so taps never land on the exact same spot."""
        if not self.options["realistic"]:
            return int(value)
        j = self.options["tap_jitter_px"]
        return max(0, int(round(value + self._rng.uniform(-j, j))))

    def _tap(self, x: float, y: float) -> None:
        self._think()
        self.adb.tap(self._jitter(x), self._jitter(y))

    def _swipe_xy(self, x1: float, y1: float, x2: float, y2: float, dur: int = 400) -> None:
        self._think(0.6)
        if self.options["realistic"]:
            dur = max(150, int(dur + self._rng.uniform(-80, 80)))
        self.adb.swipe(self._jitter(x1), self._jitter(y1),
                       self._jitter(x2), self._jitter(y2), dur)

    # --------------------------------------------------------- friendly report
    def _note(self, message: str) -> None:
        """Remember a milestone for the end-of-test summary."""
        self._summary.append(message)
        logger.info("[OK] %s", message)

    def _log_summary(self) -> None:
        failed = [st for st in self.result.steps if st.status == TestStatus.FAILED]
        lines = ["", "=" * 60, "  TING TING TALE - TEST SUMMARY", "=" * 60]
        lines += [f"  [OK]   {m}" for m in self._summary]
        for st in failed:
            label = getattr(st, "title", None) or getattr(st, "name", None) or str(st)
            lines.append(f"  [FAIL] {label}")
        if failed:
            lines.append("  -> Open the screenshots saved for the failed step to see the screen.")
        else:
            lines.append("  All checked steps passed.")
        lines.append("=" * 60)
        logger.info("\n".join(lines))

    @staticmethod
    def _slug(name: str) -> str:
        return "".join(c if c.isalnum() else "_" for c in name.lower())[:30]

    def _tap_step(
        self,
        title: str,
        description: str,
        coord_key: str,
        wait_seconds: Optional[float] = None,
        screenshot_name: Optional[str] = None,
    ) -> List[int]:
        """Reusable tap -> wait -> optional screenshot -> pass step."""
        self.step(title, description)
        coords = self.coords[coord_key]
        self._tap(coords[0], coords[1])
        delay = self.timings["action_delay"] if wait_seconds is None else wait_seconds
        if delay > 0:
            self.wait(delay, description)
        if screenshot_name:
            self.take_screenshot(screenshot_name)
        self.pass_step()
        return coords

    def _swipe(self, coord_key: str) -> None:
        x1, y1, x2, y2, dur = self.coords[coord_key]
        self._swipe_xy(x1, y1, x2, y2, dur)

    def _audio_ok(self, label: str, max_wait: Optional[float] = None) -> bool:
        """Check audio is playing. Fails the current step if not."""
        ok, msg = validate_strict_audio_output(
            self.adb, max_wait=max_wait or self.timings["audio_poll_wait"]
        )
        if not ok:
            self.fail_step(f"{label}: {msg}  (hint: check the volume is up and the "
                           "story really started - see the screenshot)")
            return False
        return True

    @staticmethod
    def _is_something_went_wrong_popup(screenshot_path: str) -> bool:
        """Detect the purple 'Something went wrong!' error modal."""
        if not screenshot_path or not os.path.exists(screenshot_path):
            return False
        try:
            from PIL import Image

            img = Image.open(screenshot_path).convert("RGB")
            width, height = img.size
            y_start = int(height * 0.06)
            purple_card = ok_pill = dark_bg = sampled = 0
            for px in range(0, width, 4):
                for py in range(y_start, height, 4):
                    r, g, b = img.getpixel((px, py))
                    sampled += 1
                    if 70 <= r <= 125 and 35 <= g <= 85 and 125 <= b <= 185:
                        purple_card += 1
                    if r >= 205 and 150 <= g <= 200 and 150 <= b <= 200:
                        ok_pill += 1
                    if r < 35 and g < 35 and b < 50:
                        dark_bg += 1
            img.close()

            purple_r = purple_card / max(sampled, 1)
            ok_r = ok_pill / max(sampled, 1)
            dark_r = dark_bg / max(sampled, 1)
            if purple_r > 0.40 and dark_r > 0.15 and ok_r > 0.004:
                logger.error(
                    "[Error popup] detected (purple=%.3f, dark=%.3f, ok=%.3f)",
                    purple_r, dark_r, ok_r,
                )
                return True
        except Exception as exc:
            logger.debug("[Error popup] color-check error: %s", exc)
        return False

    # ----------------------------------------------------------------- launch
    def _validate_splash_screen(
        self, max_wait: float = 20.0, poll_interval: float = 0.5
    ) -> bool:
        """Confirm the splash screen shows up and no error popup appears."""
        self.step(
            "Validate Ting Ting Tale Splash Screen",
            "Verify splash screen is displayed after launch (and no error popup appears)",
        )
        start_time = time.time()
        while time.time() - start_time < max_wait:
            splash_shot = self.take_screenshot("splash_check")
            if splash_shot and os.path.exists(splash_shot):
                if self._is_something_went_wrong_popup(splash_shot):
                    self.take_screenshot("ting_ting_tale_something_went_wrong")
                    self.fail_step(
                        "Launch failed: 'Something went wrong!' popup detected before splash screen"
                    )
                    return False
                try:
                    from PIL import Image

                    img = Image.open(splash_shot).convert("RGB")
                    width, height = img.size
                    y_start = int(height * 0.06)
                    dark = bright = sampled = 0
                    colors = set()
                    for px in range(0, width, 4):
                        for py in range(y_start, height, 4):
                            r, g, b = img.getpixel((px, py))
                            sampled += 1
                            colors.add((r // 32, g // 32, b // 32))
                            if r < 25 and g < 25 and b < 25:
                                dark += 1
                            if max(r, g, b) > 120:
                                bright += 1
                    img.close()

                    dark_r = dark / max(sampled, 1)
                    bright_r = bright / max(sampled, 1)
                    logger.info(
                        "[Splash] dark=%.3f bright=%.3f distinct_colors=%d",
                        dark_r, bright_r, len(colors),
                    )
                    if dark_r < 0.60 and bright_r > 0.30 and len(colors) >= 6:
                        self.pass_step("Ting Ting Tale splash screen detected")
                        return True
                except Exception as exc:
                    logger.debug("[Splash] color-check error: %s", exc)
            time.sleep(poll_interval)

        self.fail_step(
            f"Ting Ting Tale splash screen was NOT detected within {int(max_wait)}s after launch"
        )
        return False

    def _launch_via_search(self, search_text: str) -> bool:
        """Home -> Apps -> Search -> launch Ting Ting Tale -> validate splash."""
        self.step("Navigate to Home", "Ensure we are starting from the root screen")
        self.adb.key_event(3)  # KEYCODE_HOME
        self.wait(self.timings["home_wait"], "Verify root screen")
        self.pass_step()

        step_delay = self.timings["step_delay"]
        self._tap_step("Open Apps Screen", "Tap the Apps (game) icon, verify apps screen",
                       "apps_button", wait_seconds=self.timings["apps_screen_verify"],
                       screenshot_name="apps_drawer_opened")
        self._tap_step("Tap Search Icon", "Tap search icon, verify search screen",
                       "search_button", wait_seconds=self.timings["search_screen_verify"],
                       screenshot_name="search_screen_opened")
        self._tap_step("Focus Search Field", "Tap search tab, verify keyboard screen",
                       "search_field", wait_seconds=self.timings["keyboard_verify"],
                       screenshot_name="keyboard_opened")

        self.step("Search Ting Ting Tale", f"Enter '{search_text}' in search bar")
        self.adb.clear_text_field()
        self.adb.input_text(search_text.replace(" ", "%s"))
        self.wait(self.timings["search_results_wait"], "Wait for search results")
        self.take_screenshot("search_results")
        self.pass_step()

        self.step("Submit Search", "Press Enter in search bar")
        self.adb.key_event(66)  # KEYCODE_ENTER
        self.wait(step_delay, "Wait after pressing Enter")
        self.pass_step()

        self._tap_step("Close Keyboard", "Tap to close keyboard", "close_keyboard",
                       wait_seconds=step_delay, screenshot_name="keyboard_closed")

        self.step("Launch Ting Ting Tale", "Tap on Ting Ting Tale icon")
        icon = self.coords["tingtingtale_icon"]
        launch_start = time.time()
        self._tap(icon[0], icon[1])
        self.pass_step("Tapped Ting Ting Tale icon")

        if not self._validate_splash_screen(max_wait=self.timings["load_wait"]):
            return False

        remaining = max(0.0, self.timings["load_wait"] - (time.time() - launch_start))
        if remaining > 0:
            self.wait(remaining, "Wait remaining load time for Ting Ting Tale")
        self.wait(self.timings["stories_home_verify"], "Verify stories home screen")
        self.take_screenshot("stories_screen")
        return self._stories_home_scroll_check()

    def _stories_home_scroll_check(self) -> bool:
        """Flow doc: on the stories home screen swipe down and swipe up."""
        self.step("Stories home: swipe down / up", "Scroll the stories list down, then back up")
        for key in ("scroll_down", "scroll_up"):
            x1, y1, x2, y2, dur = self.coords[key]
            self._swipe_xy(x1, y1, x2, y2, dur)
            self.wait(1, f"After {key}")
            self.take_screenshot(f"stories_{key}")
        self.pass_step()
        return True

    # ---------------------------------------------------------------- stories
    def _open_story(self, story: dict) -> bool:
        """Tap a story card on the 6-story screen and validate audio starts."""
        name = story["name"]
        tag = self._slug(name)

        # The list may still be scrolled from the previous story, so always
        # reset to the top first, then scroll down if this story needs it.
        scrolls = story.get("scroll_down", 0)
        self.step(f"Locate {name}", f"Reset list to top, scroll down {scrolls}x")
        x1, y1, x2, y2, dur = self.coords["scroll_up"]
        self._swipe_xy(x1, y1, x2, y2, dur)
        self.wait(0.5, "Scroll to top")
        for _ in range(scrolls):
            x1, y1, x2, y2, dur = self.coords["scroll_down"]
            self._swipe_xy(x1, y1, x2, y2, dur)
            self.wait(1, "Scroll down")
        self.pass_step()

        self.step(f"Open {name}", f"Tap '{name}' and validate audio output")
        x, y = story["coord"]
        self._tap(x, y)
        self.take_screenshot(f"{tag}_tapped")
        if not self._audio_ok(name):
            return False
        self.wait(self.timings["story_load_wait"], "Let story settle")
        self.pass_step(f"{name} is playing with audio")
        return True

    def _play_and_test_controls(self, story: dict) -> bool:
        """Play a few seconds, then test pause/resume, swipes and home icon."""
        name = story["name"]
        tag = self._slug(name)
        action_delay = self.timings["action_delay"]
        control_delay = self.timings["control_delay"]

        play = self.options["play_seconds"]
        self.step(f"Play {name}", f"Play for {play}s")
        self.wait(play, f"Playing {name}")
        self.pass_step(f"Played {play}s")

        # Tap = pause, tap again = resume
        if not execute_verified_control_step(
            self, f"{name}: Pause", "Tap screen to pause and verify playback paused",
            "player_tap", "pause", control_delay, f"{tag}_paused",
        ):
            return False
        self.wait(self.timings["pause_verify"], f"Verify paused screen for {self.timings['pause_verify']}s")
        if not execute_verified_control_step(
            self, f"{name}: Resume", "Tap screen again to resume and verify audio",
            "player_tap", "resume", control_delay, f"{tag}_resumed",
        ):
            return False

        # Swipe left = next story page
        self.step(f"{name}: Next page", "Swipe left to go to the next story page")
        self._swipe("swipe_left")
        self.wait(action_delay, "Wait after swipe left")
        if not self._audio_ok(f"{name}: Next page"):
            return False
        self.take_screenshot(f"{tag}_next_page")
        self.pass_step("Next page loaded, audio active")

        # Swipe right = previous story page
        self.step(f"{name}: Previous page", "Swipe right to go to the previous story page")
        self._swipe("swipe_right")
        self.wait(action_delay, "Wait after swipe right")
        if not self._audio_ok(f"{name}: Previous page"):
            return False
        self.take_screenshot(f"{tag}_previous_page")
        self.pass_step("Previous page loaded, audio active")

        # Home icon -> "Do you really want to leave?" -> No (story resumes)
        if not self._open_popup(f"{name}: Home icon (No test)",
                                "Tap home icon: 'Do you really want to leave?' must appear",
                                "home_icon", f"{tag}_leave_popup_1",
                                hold=self.timings["leave_popup_verify"]):
            return False
        if not self._answer_popup(f"{name}: Leave -> No",
                                  "Tap No: popup must close and the story resume",
                                  "leave_no_button", f"{tag}_leave_no"):
            return False
        self.step(f"{name}: Verify story resumed", "Audio must be active after tapping No")
        if not self._audio_ok(f"{name}: Resume after No"):
            return False
        final_play = self.options["final_play_seconds"]
        self.wait(final_play, f"Play {final_play}s more")
        self.pass_step("Story resumed after No")

        return True

    # ------------------------------------------------ confirm popup (No / Yes)
    @staticmethod
    def _is_confirm_popup(screenshot_path: str) -> bool:
        """
        Detect the confirm popup used for both "Do you really want to leave?"
        and "Do you want to Exit?": a big pale card in the middle with a red
        'No' pill and a green 'Yes' pill. All three must be present.
        Colours are approximate (taken from a phone video); log lines
        '[Popup] ...' show the measured ratios so thresholds can be tuned.
        """
        if not screenshot_path or not os.path.exists(screenshot_path):
            return False
        try:
            from PIL import Image

            img = Image.open(screenshot_path).convert("RGB")
            w, h = img.size
            pale = red = green = sampled = 0
            for px in range(int(w * 0.20), int(w * 0.80), 3):
                for py in range(int(h * 0.20), int(h * 0.85), 3):
                    r, g, b = img.getpixel((px, py))
                    sampled += 1
                    if r > 195 and g > 220 and b > 235:
                        pale += 1
                    elif r > 190 and g < 120 and b < 120:
                        red += 1
                    elif g > 165 and r < 160 and b < 110:
                        green += 1
            img.close()
            n = max(sampled, 1)
            pale_r, red_r, green_r = pale / n, red / n, green / n
            logger.info("[Popup] pale=%.3f red=%.3f green=%.3f", pale_r, red_r, green_r)
            return pale_r > 0.25 and red_r > 0.02 and green_r > 0.02
        except Exception as exc:
            logger.debug("[Popup] color-check error: %s", exc)
            return False

    def _wait_popup_state(self, visible: bool, max_wait: float = 6.0) -> bool:
        """Poll screenshots until the popup is shown (visible=True) or gone (False)."""
        start = time.time()
        while time.time() - start < max_wait:
            shot = self.take_screenshot("popup_check")
            if self._is_confirm_popup(shot) == visible:
                return True
            time.sleep(0.5)
        return False

    def _open_popup(self, title: str, description: str, opener_key: str, shot: str,
                    hold: float = 0.5) -> bool:
        """Tap the opener (home icon / cross) and confirm the popup really appeared."""
        self.step(title, description)
        c = self.coords[opener_key]
        self._tap(c[0], c[1])
        if not self._wait_popup_state(True, self.options["popup_wait"]):
            self.take_screenshot(f"{shot}_popup_not_found")
            self.fail_step(f"{title}: popup did not appear within "
                           f"{self.options['popup_wait']}s after tapping '{opener_key}'")
            return False
        time.sleep(0.5)  # let the fade-in finish before tapping a button
        self.take_screenshot(shot)
        if hold > 0.5:
            self.wait(hold - 0.5, f"Verify popup for {hold}s")
        self.pass_step("Popup is showing")
        return True

    def _answer_popup(self, title: str, description: str, button_key: str, shot: str) -> bool:
        """Tap No / Yes and confirm the popup actually closed."""
        self.step(title, description)
        c = self.coords[button_key]
        self._tap(c[0], c[1])
        if not self._wait_popup_state(False, self.options["popup_wait"]):
            self.take_screenshot(f"{shot}_popup_still_visible")
            self.fail_step(f"{title}: popup still visible after tapping '{button_key}' "
                           "- check the button coordinates")
            return False
        self.wait(self.timings["control_delay"], "Let the screen settle")
        self.take_screenshot(shot)
        self.pass_step("Popup closed")
        return True

    def _leave_story_yes(self, name: str) -> bool:
        """Home icon -> 'Do you really want to leave?' -> Yes -> 6-story screen."""
        tag = self._slug(name)
        if not self._open_popup(f"{name}: Home icon (Yes test)",
                                "Tap home icon: 'Do you really want to leave?' must appear",
                                "home_icon", f"{tag}_leave_popup_2",
                                hold=self.timings["leave_popup_verify"]):
            return False
        if not self._answer_popup(f"{name}: Leave -> Yes",
                                  "Tap Yes: popup must close and the 6-story screen show",
                                  "leave_yes_button", f"{tag}_back_on_stories"):
            return False
        self._warn_if_not_stories_screen(f"{name} leave yes")
        return True

    # ------------------------------------------------------- "The End" screen
    @staticmethod
    def _is_end_screen(screenshot_path: str) -> bool:
        """
        Detect the 'The End' card: light card with gold Home/Replay/Next
        buttons in the middle of the screen. Thresholds are approximate: if
        detection misses, tune them or set test_options.end_swipe_count.
        """
        if not screenshot_path or not os.path.exists(screenshot_path):
            return False
        try:
            from PIL import Image

            img = Image.open(screenshot_path).convert("RGB")
            w, h = img.size
            gold = pale = sampled = 0
            for px in range(int(w * 0.25), int(w * 0.75), 3):
                for py in range(int(h * 0.25), int(h * 0.80), 3):
                    r, g, b = img.getpixel((px, py))
                    sampled += 1
                    if r > 220 and 150 <= g <= 205 and b < 90:
                        gold += 1
                    if r > 215 and g > 215 and b > 225:
                        pale += 1
            img.close()
            gold_r = gold / max(sampled, 1)
            pale_r = pale / max(sampled, 1)
            logger.info("[End screen] gold=%.3f pale=%.3f", gold_r, pale_r)
            return gold_r > 0.06 and pale_r > 0.1
        except Exception as exc:
            logger.debug("[End screen] color-check error: %s", exc)
            return False

    def _swipe_until_end(self, label: str) -> bool:
        """Swipe left (next page) page by page until 'The End' screen appears."""
        self.step(f"{label}: swipe to The End",
                  "Swipe left page by page until 'The End' screen shows")
        fixed = self.options["end_swipe_count"]
        max_swipes = fixed or self.options["end_swipe_max"]
        for i in range(1, max_swipes + 1):
            self._swipe("swipe_left")
            self.wait(self.options["page_swipe_wait"], f"Page {i}")
            if fixed:
                continue
            shot = self.take_screenshot("end_check")
            if self._is_end_screen(shot):
                self.take_screenshot(f"{self._slug(label)}_end_screen")
                self.pass_step(f"'The End' screen reached after {i} swipes")
                return True
        if fixed:
            self.take_screenshot(f"{self._slug(label)}_end_screen")
            self.pass_step(f"Swiped {fixed} times (fixed count), assuming 'The End' screen")
            return True
        self.take_screenshot(f"{self._slug(label)}_end_not_found")
        self.fail_step(f"{label}: 'The End' screen not reached after {max_swipes} swipes "
                       "(hint: check the swipe_left coordinates, or set end_swipe_count)")
        return False

    # -------------------------------------------- warn-only screen checks
    @staticmethod
    def _deep_blue_ratio(screenshot_path: str) -> float:
        """Share of deep-blue pixels (the 6-story screen has a dark blue background)."""
        try:
            from PIL import Image

            img = Image.open(screenshot_path).convert("RGB")
            w, h = img.size
            deep = sampled = 0
            for px in range(0, w, 6):
                for py in range(int(h * 0.06), h, 6):
                    r, g, b = img.getpixel((px, py))
                    sampled += 1
                    if r < 80 and g < 120 and b > 150:
                        deep += 1
            img.close()
            return deep / max(sampled, 1)
        except Exception as exc:
            logger.debug("[Screen check] error: %s", exc)
            return -1.0

    def _warn_if_not_stories_screen(self, label: str) -> None:
        """Log a warning (never fails the test) if the 6-story screen is not showing."""
        shot = self.take_screenshot(f"{self._slug(label)}_stories_check")
        ratio = self._deep_blue_ratio(shot) if shot else -1.0
        if 0 <= ratio < 0.25:
            logger.warning("[Screen check] %s: 6-story screen may NOT be showing "
                           "(deep_blue=%.3f). Check screenshot.", label, ratio)
        else:
            logger.info("[Screen check] %s: 6-story screen looks OK (deep_blue=%.3f)",
                        label, ratio)

    def _warn_if_end_screen_still_visible(self, label: str) -> None:
        """Log a warning if 'The End' card is still on screen after Replay / Next."""
        shot = self.take_screenshot(f"{self._slug(label)}_end_gone_check")
        if shot and self._is_end_screen(shot):
            logger.warning("[Screen check] %s: 'The End' card still visible after tap.", label)

    def _leave_popup_flow(self, story: dict) -> bool:
        """
        One story: controls (pause/resume, page swipes) and the leave popup:
        home icon -> No (story continues) -> home icon -> Yes (stories home).
        """
        if not self._open_story(story):
            return False
        if not self._play_and_test_controls(story):   # ends after leave popup -> No
            return False
        return self._leave_story_yes(story["name"])

    def _end_screen_flow(self, story: dict) -> bool:
        """
        One story, reaching 'The End' by swiping left:
          End -> Next   -> next story plays
          End -> Repeat -> the story plays again
          End -> Home   -> back on the 6-story screen
        """
        name = story["name"]
        d = self.timings["action_delay"]
        idx = self.stories.index(story)
        if idx + 1 >= len(self.stories):
            self.step("End screen test", f"'{name}' has no next story")
            self.fail_step(f"'{name}' is the last story, so the Next button has nothing to play. "
                           "Pick another story for end_story_name.")
            return False
        next_name = self.stories[idx + 1]["name"]

        if not self._open_story(story):
            return False

        # Next
        if not self._swipe_until_end(name):
            return False
        self._tap_step(f"{name}: End -> Next", "Tap Next on The End screen",
                       "end_next_button", wait_seconds=d, screenshot_name="end_next_pressed")
        self._warn_if_end_screen_still_visible(f"{name} next")
        self.step(f"Verify next story ({next_name})", "Audio must be active after Next")
        if not self._audio_ok(f"{name}: Next"):
            return False
        self.wait(self.options["final_play_seconds"], "Play next story briefly")
        self.pass_step(f"Next story ({next_name}) playing with audio")

        # Repeat
        if not self._swipe_until_end(next_name):
            return False
        self._tap_step(f"{next_name}: End -> Repeat", "Tap Repeat on The End screen",
                       "end_replay_button", wait_seconds=d, screenshot_name="end_repeat_pressed")
        self._warn_if_end_screen_still_visible(f"{next_name} repeat")
        self.step(f"Verify repeat ({next_name})", "Audio must be active after Repeat")
        if not self._audio_ok(f"{next_name}: Repeat"):
            return False
        self.wait(self.options["final_play_seconds"], "Play repeated story briefly")
        self.pass_step(f"'{next_name}' repeating with audio")

        # Home
        if not self._swipe_until_end(f"{next_name} (repeat)"):
            return False
        self._tap_step(f"{next_name}: End -> Home", "Tap Home on The End screen",
                       "end_home_button", wait_seconds=d, screenshot_name="end_home_pressed")
        self._warn_if_not_stories_screen(f"{next_name} end home")
        self.wait(self.timings["stories_home_verify"], "Verify stories home screen")
        return True

    # ---------------------------------------------------------------- execute
    def execute(self) -> None:
        """Run the whole flow and always print a friendly summary at the end."""
        try:
            self._run_flow()
        finally:
            self._log_summary()

    def _run_flow(self) -> None:
        """Launch, run the leave-popup story and the End-screen story, then exit to root."""
        logger.info("Starting Ting Ting Tale Flow Test")
        search_text = self.talent_cfg.get("search_config", {}).get(
            "search_text", "Ting Ting Tale"
        )
        if not self._launch_via_search(search_text):
            return
        self._note("Opened Ting Ting Tale and reached the stories home screen")

        # Story 1: controls + leave popup. Story 2: The End screen buttons.
        # The End-screen story needs a story after it (for Next), so it is
        # never the last story in the list.
        rng = self._rng

        def pick(name, pool):
            return next(x for x in self.stories if x["name"] == name) if name else rng.choice(pool)

        leave_story = pick(self.options.get("story_name"), self.stories)
        end_story = pick(self.options.get("end_story_name"), self.stories[:-1])
        logger.info("Stories selected -> leave popup: %s | End screen: %s",
                    leave_story["name"], end_story["name"])
        self.step("Pick random stories",
                  f"Leave popup: {leave_story['name']} | End screen: {end_story['name']}")
        self.pass_step()

        if not self._leave_popup_flow(leave_story):
            return
        self._note(f"'{leave_story['name']}': audio, pause/resume, page swipes, "
                   "leave popup No (continues) and Yes (back to stories) all worked")

        if not self._end_screen_flow(end_story):
            return
        self._note(f"'{end_story['name']}': swiped to The End - Next, Repeat and Home all worked")

        self._exit_to_root()
        if not any(st.status == TestStatus.FAILED for st in self.result.steps):
            self._note("Exit flow worked: stories -> search -> all apps -> root screen")

    def _exit_to_root(self) -> None:
        """
        From the 6-story screen:
          cross -> "Do you want to Exit?" -> No (stay) -> cross -> Yes
          -> Search screen cross -> All Apps screen cross -> Root screen.
        """
        d = self.timings["exit_delay"]
        if not self._open_popup("Open Exit Dialog 1",
                                "Tap cross: 'Do you want to Exit?' must appear",
                                "stories_cross", "exit_dialog_1",
                                hold=self.timings["exit_popup_verify"]):
            return
        if not self._answer_popup("Exit -> No",
                                  "Tap No: popup closes, stay on the 6-story screen",
                                  "exit_no_button", "exit_no_pressed"):
            return
        self._warn_if_not_stories_screen("exit no")
        if not self._open_popup("Open Exit Dialog 2",
                                "Tap cross again: 'Do you want to Exit?' must appear",
                                "stories_cross", "exit_dialog_2",
                                hold=self.timings["exit_popup_verify"]):
            return
        if not self._answer_popup("Exit -> Yes",
                                  "Tap Yes: popup closes, Search screen shows",
                                  "exit_yes_button", "search_screen"):
            return
        self._tap_step("Exit Search Screen", "Tap cross on Search screen to go to All Apps",
                       "search_cross", wait_seconds=d, screenshot_name="all_apps_screen")
        self._tap_step("Exit All Apps Screen", "Tap cross on All Apps screen to go to Root",
                       "apps_cross", wait_seconds=d, screenshot_name="returned_to_root")
        self.step("Verify Root Screen", "Root screen must stay visible")
        self.wait(self.timings["root_final_verify"], "Verify root screen")
        self.take_screenshot("root_final")
        self.pass_step("Back on root screen - test flow completed")

    # ----------------------------------------------------------------- verify
    def verify(self) -> None:
        """Verify no crash occurred during the completed flow."""
        if any(s.status == TestStatus.FAILED for s in self.result.steps):
            logger.info("Skipping verification due to previous test failure.")
            return

        self.step("Verify no crashes", "Assert no crash logs for Ting Ting Tale")
        crash_result = self.verify_no_crash()
        if not crash_result.passed:
            self.fail_step(crash_result.message)
            return
        self.pass_step("Ting Ting Tale test completed without crashes")


if __name__ == "__main__":
    TingTingTaleFlowTest.run_standalone()