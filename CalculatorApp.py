from kivy.app import App
from kivy.uix.widget import Widget
from kivy.core.window import Window

Window.size = (500, 700)


class MyLayout(Widget):
    def clear(self):
        self.ids.calc_input.text = '0'

    def button_press(self , key):
        prev = self.ids.calc_input.text
        if "Invalid Syntax" in prev:
            prev = ''
        if  prev == '0':
            self.ids.calc_input.text = f'{key}'
        else:
            self.ids.calc_input.text = prev + str(key)


    def function_press(self , key):
        self.ids.calc_input.text = self.ids.calc_input.text + key

    def equal_press(self):
        prior = self.ids.calc_input.text
        try:
            answer = eval(prior)
            self.ids.calc_input.text = str(answer)
        except:
            self.ids.calc_input.text = "Invalid Syntax"
        # # Addition Functionality
        # if "+" in prior:
        #     num = prior.split("+")
        #     answer = 0.0
        #     for i in num:
        #         answer += float(i)
        #     self.ids.calc_input.text = str(answer)

    def dot(self):
        prior = self.ids.calc_input.text
        num = prior.split("+")
        if "+" in num   and "." not in num[-1]:
            prior = f'{prior}.'
            self.ids.calc_input.text = prior
        elif '.' in prior :
            pass
        else:
            prior = f'{prior}.'
            self.ids.calc_input.text = prior
    def remove(self):
        prior = self.ids.calc_input.text

        prior =prior[:-1]
        if prior == '':
            self.ids.calc_input.text = '0'
        else:
            self.ids.calc_input.text = prior
    def sign_(self):
        prior = self.ids.calc_input.text

        if '-' in prior:
            prior = f'{prior.replace("-","")}'
        else:
            prior = f'-{prior}'
        self.ids.calc_input.text = prior
class CalculatorApp(App):
    def build(self):
        Window.clearscreen = (1,1,1,1)
        return MyLayout()


if __name__ == '__main__':
    CalculatorApp().run()