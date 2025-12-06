from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
import requests

class ResultApp(App):
    def build(self):
        self.layout = BoxLayout(orientation='vertical', padding=10, spacing=10)

        self.roll_input = TextInput(hint_text='Enter Roll Number', multiline=False, size_hint=(1, 0.1))
        self.result_label = Label(text='', size_hint=(1, 0.6))

        get_button = Button(text='Get Result', size_hint=(1, 0.2))
        get_button.bind(on_press=self.fetch_result)

        self.layout.add_widget(self.roll_input)
        self.layout.add_widget(get_button)
        self.layout.add_widget(self.result_label)

        return self.layout

    def fetch_result(self, instance):
        roll_no = self.roll_input.text.strip()
        if roll_no == '':
            self.result_label.text = "Please enter a roll number."
            return

        try:
            # Replace the below URL with your actual Render URL
            response = requests.get(f"https://student-result-api-5wun.onrender.com/api/result/{roll_no}")
            if response.status_code == 200:
                data = response.json()
                self.result_label.text = (
                    f"Name: {data['name']}\n"
                    f"Course: {data['course']}\n"
                    f"Marks: {data['marks']}"
                )
            else:
                self.result_label.text = "Result not found."
        except Exception as e:
            self.result_label.text = f"Error: {str(e)}"

if __name__ == '__main__':
    ResultApp().run()
