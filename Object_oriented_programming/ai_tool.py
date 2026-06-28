
class AItool:

    name:str
    vendor:str
    model:int

    def chat(self):
        print("Welcome to chats....")

    def image_generation(self):
        print("Generating image....")

gpt = AItool()
gpt.chat()
gpt.image_generation()

claude = AItool()
claude.chat()
claude.image_generation()
