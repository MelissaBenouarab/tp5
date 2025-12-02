from Story import Story

class Builder:
    """
    Interface abstraite pour la création des composants d'une Story.
    """
    def __init__(self):
        self.story = Story()

    def _build_image(self):
        pass

    def _build_music(self):
        pass

    def _build_effet(self):
        pass

    def _build_video(self):
        pass
