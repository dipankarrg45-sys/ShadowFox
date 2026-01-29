class MobilePhone:
    def __init__(self, dual_sim, front_camera, rear_camera, ram, storage):
        self.ScreenType = "Touch Screen"
        self.NetworkType = "4G/5G"
        self.DualSim = dual_sim
        self.FrontCamera = front_camera
        self.RearCamera = rear_camera
        self.RAM = ram
        self.Storage = storage

    # Basic functionalities
    def make_call(self, number):
        print("Calling", number)

    def receive_call(self, number):
        print("Incoming call from", number)

    def take_a_picture(self):
        print("Picture taken using", self.RearCamera, "camera")

class Apple(MobilePhone):
    def __init__(self, dual_sim, front_camera, rear_camera, ram, storage, model):
        super().__init__(dual_sim, front_camera, rear_camera, ram, storage)
        self.Brand = "Apple"
        self.Model = model

    def show_details(self):
        print(self.Brand, self.Model, "-", self.RAM, "RAM,", self.Storage, "Storage")

class Samsung(MobilePhone):
    def __init__(self, dual_sim, front_camera, rear_camera, ram, storage, model):
        super().__init__(dual_sim, front_camera, rear_camera, ram, storage)
        self.Brand = "Samsung"
        self.Model = model

    def show_details(self):
        print(self.Brand, self.Model, "-", self.RAM, "RAM,", self.Storage, "Storage")

apple1 = Apple(False, "12MP", "48MP", "4GB", "64GB", "iPhone 13")
apple2 = Apple(False, "16MP", "32MP", "6GB", "128GB", "iPhone 14")

apple1.show_details()
apple1.make_call("9876543210")

apple2.show_details()
apple2.take_a_picture()

samsung1 = Samsung(True, "8MP", "32MP", "4GB", "64GB", "Galaxy S21")
samsung2 = Samsung(True, "16MP", "48MP", "6GB", "128GB", "Galaxy S23")

samsung1.show_details()
samsung1.receive_call("9123456780")

samsung2.show_details()
samsung2.take_a_picture()



