import os

# ===============================
# Configurations
# ===============================
project_name = "MyKivyApp"
package_name = "mykivyapp"
package_domain = "org.example"
version = "0.1"

# Paths
base_path = os.getcwd()
project_path = os.path.join(base_path, project_name)
kv_file = os.path.join(project_path, "my.kv")
main_file = os.path.join(project_path, "main.py")
buildozer_file = os.path.join(project_path, "buildozer.spec")

# ===============================
# Step 1: Create Project Folder
# ===============================
os.makedirs(project_path, exist_ok=True)
print(f"[+] Created project folder: {project_path}")

# ===============================
# Step 2: Create main.py
# ===============================
main_py_content = """from kivy.app import App
from kivy.lang import Builder

Builder.load_file("my.kv")

class MyApp(App):
    def on_button_click(self):
        self.root.ids.my_label.text = "Button Pressed!"

if __name__ == "__main__":
    MyApp().run()
"""

with open(main_file, "w", encoding="utf-8") as f:
    f.write(main_py_content)
print(f"[+] Created main.py")

# ===============================
# Step 3: Create .kv file
# ===============================
kv_content = """BoxLayout:
    orientation: 'vertical'
    padding: 10
    spacing: 10

    Label:
        id: my_label
        text: 'Hello Android!'
        font_size: 24

    Button:
        text: 'Click Me'
        size_hint_y: 0.2
        on_press: app.on_button_click()
"""

with open(kv_file, "w", encoding="utf-8") as f:
    f.write(kv_content)
print(f"[+] Created my.kv")

# ===============================
# Step 4: Create buildozer.spec
# ===============================
buildozer_content = f"""[app]
title = {project_name}
package.name = {package_name}
package.domain = {package_domain}
source.include_exts = py,png,jpg,kv,atlas
version = {version}
requirements = python3,kivy
orientation = portrait

[buildozer]
log_level = 2
"""

with open(buildozer_file, "w", encoding="utf-8") as f:
    f.write(buildozer_content)
print(f"[+] Created buildozer.spec")

# ===============================
# Step 5: Instructions
# ===============================
cd_path = base_path.replace(":", "").replace("\\", "/").replace(" ", "\\ ")
instructions = f"""
=======================================================
Project setup is complete! ✅
-------------------------------------------------------
Next steps to generate APK:

1️⃣ Open WSL Ubuntu:
   wsl -d Ubuntu-22.04

2️⃣ Navigate to your project folder:
   cd /mnt/c/{cd_path}/{project_name}

3️⃣ Create Python venv and activate:
   python3 -m venv ~/.venv
   source ~/.venv/bin/activate

4️⃣ Install dependencies:
   pip install --upgrade pip
   pip install buildozer kivy

5️⃣ Build APK:
   buildozer -v android debug

6️⃣ APK output will be in:
   bin/{project_name}-{version}-debug.apk
=======================================================
"""

print(instructions)
