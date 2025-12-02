class StoryDirector:
    """
    Configure la construction selon le type de story voulu.
    """
    def construct(self, builder):
        self.builder = builder

    def basic_story(self):
        self.builder._build_image()

    def story_with_music(self):
        self.builder._build_image()
        self.builder._build_music()

    def video_story(self):
        self.builder._build_video()
        self.builder._build_effet()
