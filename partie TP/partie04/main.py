from ConcreteBuilder import SocialMediaConcreteBuilder
from StoryDirector import StoryDirector

def main():
    # ----- Story Facebook -----
    facebook_builder = SocialMediaConcreteBuilder("Facebook")
    director = StoryDirector()
    director.construct(facebook_builder)
    director.basic_story()
    story = facebook_builder.story
    story.show()

    # ----- Story Instagram -----
    instagram_builder = SocialMediaConcreteBuilder("Instagram")
    director.construct(instagram_builder)
    director.video_story()
    story = instagram_builder.story
    story.show()

if __name__ == "__main__":
    main()
