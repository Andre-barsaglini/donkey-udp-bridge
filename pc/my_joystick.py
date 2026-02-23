from donkeycar.parts.controller import Joystick, JoystickController

class MyJoystick(Joystick):
    def __init__(self, *args, **kwargs):
        super(MyJoystick, self).__init__(*args, **kwargs)
        self.axis_names = {
            0x00: 'X',   # ABS_X
            0x01: 'Y',   # ABS_Y
        }

class MyJoystickController(JoystickController):
    def __init__(self, *args, **kwargs):
        super(MyJoystickController, self).__init__(*args, **kwargs)

    def init_js(self):
        try:
            self.js = MyJoystick(self.dev_fn)
            self.js.init()
        except FileNotFoundError:
            print(self.dev_fn, "not found.")
            self.js = None
        return self.js is not None

    def init_trigger_maps(self):
        self.button_down_trigger_map = {}
        self.axis_trigger_map = {
            'X': self.set_steering,
            'Y': self.set_throttle,
        }