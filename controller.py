from model import PasswordModel
from view import PasswordView

class PasswordController:
    def run(self):
        pwd = PasswordView.prompt_password()
        pm = PasswordModel(pwd)
        score = pm.check_strength()
        PasswordView.display_strength(score)

        if PasswordView.offer_generate():
            gen_pwd = pm.generate_password()
            PasswordView.show_generated(gen_pwd)
