from typing import Optional
from aqt.browser.previewer import Previewer
from anki.hooks import wrap

class PreviewerReloader:

    previewer: Optional[Previewer] = None

    def set_previewer(self, previewer: Previewer) -> None:
        self.previewer = previewer
        previewer._close_callback = wrap(previewer._close_callback, self.cleanup, "before")

    def on_model_updated(self) -> None:
        if self.previewer == None:
            return
        
        # Set `_last_state` of previewer to None to force the previewer to reload
        self.previewer._last_state = None
    
    def cleanup(self) -> None:
        self.previewer = None
