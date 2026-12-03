"""Local adapter for the original R50 checkout; it never writes media.
The independently authored grounded module is the runtime presentation logic.
"""
from pathlib import Path
import hashlib

BASE_SCREEN_SHA256 = "e3c99183b6fd6ec7b10d72ccedab94d2af8b753f13d1fce7d60c4912355dd7f7"

def compose_screen(base_screen: str, grounded_source: str) -> str:
    if hashlib.sha256(base_screen.encode()).hexdigest() != BASE_SCREEN_SHA256:
        raise ValueError("Wrong original screen revision; review adapter before using another revision")
    start = base_screen.index(" function runnerChef(")
    end = base_screen.index(" function combatPose(", start)
    host = """ let runnerChef = KitchenGrounded.lobbyPresenter({
  context: g,
  projectFoot(actor, project) {
   const coordinate = runnerPos(actor);
   return project({x: coordinate[0], y: coordinate[1]});
  },
  edge(actor) {
   return {from: activeLayout.nodes[actor.at], to: activeLayout.nodes[actor.next],
    moving: actor.at !== actor.next};
  },
  initialFacing(actor) {
   const destination = activeLayout.nodes[actor.goal], current = activeLayout.nodes[actor.at];
   return destination && destination.x < current.x ? -1 : 1;
  },
  usesPortrait(outfit) {
   return outfit !== 0 || !motionSheetReady(images.chefMotion41);
  },
  portraitAnchor(outfit) {
   // Known original RGBA pose-1 support boundaries measured locally.
   // Unknown or unavailable atlases retain a conservative unit anchor.
   const available = outfit >= 9 && outfit <= 12 && images.finalGarments?.width
    ? { image: images.finalGarments, height: 768 }
    : outfit >= 1 && outfit <= 8 && images.garments?.width
      ? { image: images.garments, height: 1536 } : null;
   if (available) return {x: .5, y: available.image.width === 768 &&
     available.image.height === available.height ? 187 / 192 : .93};
   const actors = images.actors;
   return {x: .5, y: actors?.width === 880 && actors.height === 880 ? 218 / 220 : .93};
  },
  paintPortrait(rect, outfit) {
   chefArt(1, rect.x, rect.y, rect.width, outfit);
  },
  paintMotion(foot, size, outfit, age, facing, moving) {
   chefMotion(1, foot.x, foot.y, size, outfit, 'walk', age, facing, moving);
  }
 });
"""
    # Classic-script host; no inline asset data is created.
    return grounded_source + "\n" + base_screen[:start] + host + base_screen[end:]

def compose_entry(root: Path, grounded_source: str) -> str:
    """Reconstitute in memory for actual original-entry tests; never persist the embedded HTML."""
    original = (root / "wechat/screen.js").read_text()
    entry = (root / "play.html").read_text()
    if entry.count(original) != 1:
        raise ValueError("Embedded screen no longer matches exact source")
    return entry.replace(original, compose_screen(original, grounded_source), 1)
