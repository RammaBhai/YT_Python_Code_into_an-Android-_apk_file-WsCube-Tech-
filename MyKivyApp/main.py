from kivy.app import App
from kivy.lang import Builder

Builder.load_file("my.kv")

class MyApp(App):
    def on_button_click(self):
        self.root.ids.my_label.text = "Button Pressed!"

if __name__ == "__main__":
    MyApp().run()
