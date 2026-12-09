from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.core.window import Window

class GiaiPhuongTrinhBac2(App):
    def build(self):
        self.title = "GIAI_PHUONG_TRINH_BAC_2"
        Window.clearcolor = (0.95, 0.95, 0.95, 1) # Màu nền xám sáng
        
        # Khung chính (có viền bao quanh)
        main_layout = BoxLayout(orientation='vertical', padding=40, spacing=20)
        
        # 1. Tiêu đề
        main_layout.add_widget(Label(
            text="GIAI PHUONG TRINH BAC 2",
            font_size='24sp',
            color=(0.1, 0.2, 0.5, 1), # Chữ màu xanh đậm
            size_hint=(1, 0.2)
        ))
        
        # 2. Khung chứa 3 ô nhập (để thu nhỏ chiều cao)
        input_layout = BoxLayout(orientation='vertical', spacing=15, size_hint=(1, 0.4))
        
        # Tạo hàm phụ để tạo ô nhập cho gọn code
        def tao_o_nhap(chu_goi_y):
            return TextInput(
                hint_text=chu_goi_y, 
                multiline=False, 
                input_filter='float',
                font_size='18sp',
                size_hint=(1, 0.25) # Chiều cao thu nhỏ lại
            )
            
        self.o_a = tao_o_nhap("Nhap he so a")
        self.o_b = tao_o_nhap("Nhap he so b")
        self.o_c = tao_o_nhap("Nhap he so c")
        
        input_layout.add_widget(self.o_a)
        input_layout.add_widget(self.o_b)
        input_layout.add_widget(self.o_c)
        main_layout.add_widget(input_layout)
        
        # 3. Nút bấm (To hơn, bo góc, màu xanh lá)
        nut_giai = Button(
            text="GIAI PHUONG TRINH", 
            font_size='20sp',
            background_color=(0.2, 0.7, 0.3, 1), # Màu xanh lá
            size_hint=(0.6, 0.2), # Chiều rộng 60%, chiều cao 20%
            pos_hint={'center_x': 0.5} # Căn giữa
        )
        nut_giai.bind(on_press=self.giai_pt)
        main_layout.add_widget(nut_giai)
        
        # 4. Nhãn kết quả
        self.ket_qua = Label(
            text="Ket qua se hien thi o day...", 
            font_size='20sp', 
            color=(0.8, 0.1, 0.1, 1), # Chữ màu đỏ
            size_hint=(1, 0.3)
        )
        main_layout.add_widget(self.ket_qua)
        
        return main_layout
    
    def giai_pt(self, instance):
        try:
            a = float(self.o_a.text)
            b = float(self.o_b.text)
            c = float(self.o_c.text)
        except ValueError:
            self.ket_qua.text = "Loi: Vui long nhap so!"
            return
        
        if a == 0:
            if b == 0:
                self.ket_qua.text = "Vo nghiem" if c != 0 else "Vo so nghiem"
            else:
                self.ket_qua.text = f"PT bac 1: x = {-c/b:.2f}"
            return
        
        delta = b*b - 4*a*c
        if delta < 0:
            self.ket_qua.text = "Vo nghiem (delta < 0)"
        elif delta == 0:
            self.ket_qua.text = f"Nghiem kep: x = {-b/(2*a):.2f}"
        else:
            x1 = (-b + delta**0.5) / (2*a)
            x2 = (-b - delta**0.5) / (2*a)
            self.ket_qua.text = f"x1 = {x1:.2f}\nx2 = {x2:.2f}"

if __name__ == '__main__':
    GiaiPhuongTrinhBac2().run()