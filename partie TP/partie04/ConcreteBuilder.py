from Builder import Builder

class SocialMediaConcreteBuilder(Builder):
    """
    Construit les composants d'une Story pour Facebook ou Instagram.
    Une seule classe suffit, il suffit de spécifier la plateforme.
    """
    def __init__(self, plateforme):
        super().__init__()
        self.plateforme = plateforme

    def _build_image(self):
        self.story.add(f"Image pour {self.plateforme}")

    def _build_music(self):
        self.story.add(f"Musique pour {self.plateforme}")

    def _build_effet(self):
        self.story.add(f"Effet spécial pour {self.plateforme}")

    def _build_video(self):
        self.story.add(f"Vidéo pour {self.plateforme}")
