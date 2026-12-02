
import os, json, sqlite3, datetime, textwrap
from kivy.app import App
from kivy.lang import Builder
from kivy.metrics import dp
from kivy.properties import StringProperty, NumericProperty
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.image import Image
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.popup import Popup
from kivy.uix.textinput import TextInput
from kivy.core.window import Window
from kivy.clock import Clock

Window.clearcolor = (0.035, 0.043, 0.055, 1)

CATALOG = [{'id': '001', 'brand': 'Toyota', 'name': 'Toyota GR Supra MK5', 'price': 2500000000, 'image': 'assets/cars/001.jpg'}, {'id': '002', 'brand': 'Toyota', 'name': 'Toyota GR86', 'price': 1000000000, 'image': 'assets/cars/002.jpg'}, {'id': '003', 'brand': 'Toyota', 'name': 'Toyota GR Yaris', 'price': 900000000, 'image': 'assets/cars/003.jpg'}, {'id': '004', 'brand': 'Toyota', 'name': 'Toyota GR Corolla', 'price': 1100000000, 'image': 'assets/cars/004.jpg'}, {'id': '005', 'brand': 'Toyota', 'name': 'Toyota Land Cruiser 300', 'price': 2500000000, 'image': 'assets/cars/005.jpg'}, {'id': '006', 'brand': 'Toyota', 'name': 'Toyota Alphard Hybrid', 'price': 1700000000, 'image': 'assets/cars/006.jpg'}, {'id': '007', 'brand': 'Nissan', 'name': 'Nissan GT-R R35', 'price': 4000000000, 'image': 'assets/cars/007.jpg'}, {'id': '008', 'brand': 'Nissan', 'name': 'Nissan Skyline GT-R R34', 'price': 3500000000, 'image': 'assets/cars/008.jpg'}, {'id': '009', 'brand': 'Nissan', 'name': 'Nissan Silvia S15', 'price': 1500000000, 'image': 'assets/cars/009.jpg'}, {'id': '010', 'brand': 'Nissan', 'name': 'Nissan Fairlady Z', 'price': 1800000000, 'image': 'assets/cars/010.jpg'}, {'id': '011', 'brand': 'Nissan', 'name': 'Nissan GT-R Nismo', 'price': 5000000000, 'image': 'assets/cars/011.jpg'}, {'id': '012', 'brand': 'Honda', 'name': 'Honda Civic Type R FL5', 'price': 1500000000, 'image': 'assets/cars/012.jpg'}, {'id': '013', 'brand': 'Honda', 'name': 'Honda NSX Type R', 'price': 3500000000, 'image': 'assets/cars/013.jpg'}, {'id': '014', 'brand': 'Honda', 'name': 'Honda S2000', 'price': 1200000000, 'image': 'assets/cars/014.jpg'}, {'id': '015', 'brand': 'Honda', 'name': 'Honda Integra Type R', 'price': 1000000000, 'image': 'assets/cars/015.jpg'}, {'id': '016', 'brand': 'Honda', 'name': 'Honda Civic RS', 'price': 650000000, 'image': 'assets/cars/016.jpg'}, {'id': '017', 'brand': 'Mitsubishi', 'name': 'Mitsubishi Lancer Evo IX', 'price': 1200000000, 'image': 'assets/cars/017.jpg'}, {'id': '018', 'brand': 'Mitsubishi', 'name': 'Mitsubishi Lancer Evo X', 'price': 1100000000, 'image': 'assets/cars/018.jpg'}, {'id': '019', 'brand': 'Mitsubishi', 'name': 'Mitsubishi Pajero Sport', 'price': 750000000, 'image': 'assets/cars/019.jpg'}, {'id': '020', 'brand': 'Mitsubishi', 'name': 'Mitsubishi Eclipse Cross', 'price': 550000000, 'image': 'assets/cars/020.jpg'}, {'id': '021', 'brand': 'Subaru', 'name': 'Subaru WRX STI', 'price': 1300000000, 'image': 'assets/cars/021.jpg'}, {'id': '022', 'brand': 'Subaru', 'name': 'Subaru BRZ', 'price': 950000000, 'image': 'assets/cars/022.jpg'}, {'id': '023', 'brand': 'Subaru', 'name': 'Subaru Impreza WRX', 'price': 850000000, 'image': 'assets/cars/023.jpg'}, {'id': '024', 'brand': 'Mazda', 'name': 'Mazda RX-7 FD', 'price': 1500000000, 'image': 'assets/cars/024.jpg'}, {'id': '025', 'brand': 'Mazda', 'name': 'Mazda RX-8', 'price': 550000000, 'image': 'assets/cars/025.jpg'}, {'id': '026', 'brand': 'Mazda', 'name': 'Mazda MX-5 Miata', 'price': 850000000, 'image': 'assets/cars/026.jpg'}, {'id': '027', 'brand': 'Mazda', 'name': 'Mazda 3 Hatchback', 'price': 650000000, 'image': 'assets/cars/027.jpg'}, {'id': '028', 'brand': 'BMW', 'name': 'BMW M2 Competition', 'price': 1800000000, 'image': 'assets/cars/028.jpg'}, {'id': '029', 'brand': 'BMW', 'name': 'BMW M3 Competition', 'price': 2200000000, 'image': 'assets/cars/029.jpg'}, {'id': '030', 'brand': 'BMW', 'name': 'BMW M4 CSL', 'price': 3500000000, 'image': 'assets/cars/030.jpg'}, {'id': '031', 'brand': 'BMW', 'name': 'BMW M5 Competition', 'price': 2800000000, 'image': 'assets/cars/031.jpg'}, {'id': '032', 'brand': 'BMW', 'name': 'BMW M8 Competition', 'price': 3500000000, 'image': 'assets/cars/032.jpg'}, {'id': '033', 'brand': 'BMW', 'name': 'BMW XM Label', 'price': 5500000000, 'image': 'assets/cars/033.jpg'}, {'id': '034', 'brand': 'BMW', 'name': 'BMW i8', 'price': 2500000000, 'image': 'assets/cars/034.jpg'}, {'id': '035', 'brand': 'Mercedes-Benz', 'name': 'Mercedes AMG GT', 'price': 3500000000, 'image': 'assets/cars/035.jpg'}, {'id': '036', 'brand': 'Mercedes-Benz', 'name': 'Mercedes AMG GT Black Series', 'price': 8000000000, 'image': 'assets/cars/036.jpg'}, {'id': '037', 'brand': 'Mercedes-Benz', 'name': 'Mercedes C63 AMG', 'price': 2200000000, 'image': 'assets/cars/037.jpg'}, {'id': '038', 'brand': 'Mercedes-Benz', 'name': 'Mercedes E63 AMG', 'price': 2800000000, 'image': 'assets/cars/038.jpg'}, {'id': '039', 'brand': 'Mercedes-Benz', 'name': 'Mercedes G63 AMG', 'price': 6500000000, 'image': 'assets/cars/039.jpg'}, {'id': '040', 'brand': 'Mercedes-Benz', 'name': 'Mercedes SL63 AMG', 'price': 4500000000, 'image': 'assets/cars/040.jpg'}, {'id': '041', 'brand': 'Mercedes-Benz', 'name': 'Mercedes SLS AMG', 'price': 5000000000, 'image': 'assets/cars/041.jpg'}, {'id': '042', 'brand': 'Audi', 'name': 'Audi R8 V10', 'price': 3500000000, 'image': 'assets/cars/042.jpg'}, {'id': '043', 'brand': 'Audi', 'name': 'Audi RS6 Avant', 'price': 2800000000, 'image': 'assets/cars/043.jpg'}, {'id': '044', 'brand': 'Audi', 'name': 'Audi RS7 Sportback', 'price': 2700000000, 'image': 'assets/cars/044.jpg'}, {'id': '045', 'brand': 'Audi', 'name': 'Audi RS3', 'price': 1800000000, 'image': 'assets/cars/045.jpg'}, {'id': '046', 'brand': 'Audi', 'name': 'Audi RS e-tron GT', 'price': 3000000000, 'image': 'assets/cars/046.jpg'}, {'id': '047', 'brand': 'Porsche', 'name': 'Porsche 911 GT3 RS', 'price': 8500000000, 'image': 'assets/cars/047.jpg'}, {'id': '048', 'brand': 'Porsche', 'name': 'Porsche 911 Turbo S', 'price': 7500000000, 'image': 'assets/cars/048.jpg'}, {'id': '049', 'brand': 'Porsche', 'name': 'Porsche 911 GT2 RS', 'price': 9000000000, 'image': 'assets/cars/049.jpg'}, {'id': '050', 'brand': 'Porsche', 'name': 'Porsche 718 Cayman GT4 RS', 'price': 5000000000, 'image': 'assets/cars/050.jpg'}, {'id': '051', 'brand': 'Porsche', 'name': 'Porsche Taycan Turbo GT', 'price': 5500000000, 'image': 'assets/cars/051.jpg'}, {'id': '052', 'brand': 'Porsche', 'name': 'Porsche 918 Spyder', 'price': 20000000000, 'image': 'assets/cars/052.jpg'}, {'id': '053', 'brand': 'Ferrari', 'name': 'Ferrari 488 Pista', 'price': 8500000000, 'image': 'assets/cars/053.jpg'}, {'id': '054', 'brand': 'Ferrari', 'name': 'Ferrari F8 Tributo', 'price': 8000000000, 'image': 'assets/cars/054.jpg'}, {'id': '055', 'brand': 'Ferrari', 'name': 'Ferrari 296 GTB', 'price': 7500000000, 'image': 'assets/cars/055.jpg'}, {'id': '056', 'brand': 'Ferrari', 'name': 'Ferrari SF90 Stradale', 'price': 12000000000, 'image': 'assets/cars/056.jpg'}, {'id': '057', 'brand': 'Ferrari', 'name': 'Ferrari LaFerrari', 'price': 80000000000, 'image': 'assets/cars/057.jpg'}, {'id': '058', 'brand': 'Ferrari', 'name': 'Ferrari 812 Superfast', 'price': 10000000000, 'image': 'assets/cars/058.jpg'}, {'id': '059', 'brand': 'Ferrari', 'name': 'Ferrari F40', 'price': 50000000000, 'image': 'assets/cars/059.jpg'}, {'id': '060', 'brand': 'Ferrari', 'name': 'Ferrari Daytona SP3', 'price': 70000000000, 'image': 'assets/cars/060.jpg'}, {'id': '061', 'brand': 'Lamborghini', 'name': 'Lamborghini Aventador SVJ', 'price': 15000000000, 'image': 'assets/cars/061.jpg'}, {'id': '062', 'brand': 'Lamborghini', 'name': 'Lamborghini Huracan STO', 'price': 10000000000, 'image': 'assets/cars/062.jpg'}, {'id': '063', 'brand': 'Lamborghini', 'name': 'Lamborghini Revuelto', 'price': 18000000000, 'image': 'assets/cars/063.jpg'}, {'id': '064', 'brand': 'Lamborghini', 'name': 'Lamborghini Urus Performante', 'price': 9000000000, 'image': 'assets/cars/064.jpg'}, {'id': '065', 'brand': 'Lamborghini', 'name': 'Lamborghini Sian', 'price': 45000000000, 'image': 'assets/cars/065.jpg'}, {'id': '066', 'brand': 'Lamborghini', 'name': 'Lamborghini Centenario', 'price': 40000000000, 'image': 'assets/cars/066.jpg'}, {'id': '067', 'brand': 'Lamborghini', 'name': 'Lamborghini Veneno', 'price': 100000000000, 'image': 'assets/cars/067.jpg'}, {'id': '068', 'brand': 'McLaren', 'name': 'McLaren 720S', 'price': 9000000000, 'image': 'assets/cars/068.jpg'}, {'id': '069', 'brand': 'McLaren', 'name': 'McLaren 765LT', 'price': 12000000000, 'image': 'assets/cars/069.jpg'}, {'id': '070', 'brand': 'McLaren', 'name': 'McLaren Artura', 'price': 8000000000, 'image': 'assets/cars/070.jpg'}, {'id': '071', 'brand': 'McLaren', 'name': 'McLaren P1', 'price': 50000000000, 'image': 'assets/cars/071.jpg'}, {'id': '072', 'brand': 'McLaren', 'name': 'McLaren Senna', 'price': 45000000000, 'image': 'assets/cars/072.jpg'}, {'id': '073', 'brand': 'McLaren', 'name': 'McLaren Speedtail', 'price': 60000000000, 'image': 'assets/cars/073.jpg'}, {'id': '074', 'brand': 'Bugatti', 'name': 'Bugatti Veyron', 'price': 35000000000, 'image': 'assets/cars/074.jpg'}, {'id': '075', 'brand': 'Bugatti', 'name': 'Bugatti Chiron', 'price': 60000000000, 'image': 'assets/cars/075.jpg'}, {'id': '076', 'brand': 'Bugatti', 'name': 'Bugatti Chiron Super Sport', 'price': 80000000000, 'image': 'assets/cars/076.jpg'}, {'id': '077', 'brand': 'Bugatti', 'name': 'Bugatti Divo', 'price': 100000000000, 'image': 'assets/cars/077.jpg'}, {'id': '078', 'brand': 'Bugatti', 'name': 'Bugatti Bolide', 'price': 120000000000, 'image': 'assets/cars/078.jpg'}, {'id': '079', 'brand': 'Bugatti', 'name': 'Bugatti Mistral', 'price': 90000000000, 'image': 'assets/cars/079.jpg'}, {'id': '080', 'brand': 'Koenigsegg', 'name': 'Koenigsegg Agera RS', 'price': 100000000000, 'image': 'assets/cars/080.jpg'}, {'id': '081', 'brand': 'Koenigsegg', 'name': 'Koenigsegg Jesko', 'price': 120000000000, 'image': 'assets/cars/081.jpg'}, {'id': '082', 'brand': 'Koenigsegg', 'name': 'Koenigsegg Regera', 'price': 110000000000, 'image': 'assets/cars/082.jpg'}, {'id': '083', 'brand': 'Koenigsegg', 'name': 'Koenigsegg Gemera', 'price': 100000000000, 'image': 'assets/cars/083.jpg'}, {'id': '084', 'brand': 'Koenigsegg', 'name': 'Koenigsegg CC850', 'price': 130000000000, 'image': 'assets/cars/084.jpg'}, {'id': '085', 'brand': 'Pagani', 'name': 'Pagani Huayra', 'price': 80000000000, 'image': 'assets/cars/085.jpg'}, {'id': '086', 'brand': 'Pagani', 'name': 'Pagani Zonda R', 'price': 90000000000, 'image': 'assets/cars/086.jpg'}, {'id': '087', 'brand': 'Pagani', 'name': 'Pagani Utopia', 'price': 110000000000, 'image': 'assets/cars/087.jpg'}, {'id': '088', 'brand': 'Pagani', 'name': 'Pagani Huayra BC', 'price': 95000000000, 'image': 'assets/cars/088.jpg'}, {'id': '089', 'brand': 'Rolls-Royce', 'name': 'Rolls-Royce Ghost', 'price': 18000000000, 'image': 'assets/cars/089.jpg'}, {'id': '090', 'brand': 'Rolls-Royce', 'name': 'Rolls-Royce Phantom', 'price': 25000000000, 'image': 'assets/cars/090.jpg'}, {'id': '091', 'brand': 'Rolls-Royce', 'name': 'Rolls-Royce Cullinan', 'price': 22000000000, 'image': 'assets/cars/091.jpg'}, {'id': '092', 'brand': 'Rolls-Royce', 'name': 'Rolls-Royce Spectre', 'price': 20000000000, 'image': 'assets/cars/092.jpg'}, {'id': '093', 'brand': 'Bentley', 'name': 'Bentley Continental GT', 'price': 12000000000, 'image': 'assets/cars/093.jpg'}, {'id': '094', 'brand': 'Bentley', 'name': 'Bentley Flying Spur', 'price': 11000000000, 'image': 'assets/cars/094.jpg'}, {'id': '095', 'brand': 'Bentley', 'name': 'Bentley Bentayga', 'price': 10000000000, 'image': 'assets/cars/095.jpg'}, {'id': '096', 'brand': 'Ford', 'name': 'Ford Mustang GT', 'price': 2500000000, 'image': 'assets/cars/096.jpg'}, {'id': '097', 'brand': 'Ford', 'name': 'Ford Mustang Shelby GT500', 'price': 4000000000, 'image': 'assets/cars/097.jpg'}, {'id': '098', 'brand': 'Ford', 'name': 'Ford GT', 'price': 15000000000, 'image': 'assets/cars/098.jpg'}, {'id': '099', 'brand': 'Ford', 'name': 'Ford Mustang Dark Horse', 'price': 3000000000, 'image': 'assets/cars/099.jpg'}, {'id': '100', 'brand': 'Chevrolet', 'name': 'Chevrolet Corvette C8', 'price': 3500000000, 'image': 'assets/cars/100.jpg'}, {'id': '101', 'brand': 'Chevrolet', 'name': 'Chevrolet Corvette Z06', 'price': 5000000000, 'image': 'assets/cars/101.jpg'}, {'id': '102', 'brand': 'Chevrolet', 'name': 'Chevrolet Camaro ZL1', 'price': 3000000000, 'image': 'assets/cars/102.jpg'}, {'id': '103', 'brand': 'Dodge', 'name': 'Dodge Challenger Hellcat', 'price': 2500000000, 'image': 'assets/cars/103.jpg'}, {'id': '104', 'brand': 'Dodge', 'name': 'Dodge Charger SRT', 'price': 2200000000, 'image': 'assets/cars/104.jpg'}, {'id': '105', 'brand': 'Dodge', 'name': 'Dodge Challenger Demon 170', 'price': 4500000000, 'image': 'assets/cars/105.jpg'}, {'id': '106', 'brand': 'Tesla', 'name': 'Tesla Model S Plaid', 'price': 2500000000, 'image': 'assets/cars/106.jpg'}, {'id': '107', 'brand': 'Tesla', 'name': 'Tesla Model 3 Performance', 'price': 1000000000, 'image': 'assets/cars/107.jpg'}, {'id': '108', 'brand': 'Tesla', 'name': 'Tesla Model X Plaid', 'price': 2800000000, 'image': 'assets/cars/108.jpg'}, {'id': '109', 'brand': 'Aston Martin', 'name': 'Aston Martin DBS', 'price': 12000000000, 'image': 'assets/cars/109.jpg'}, {'id': '110', 'brand': 'Aston Martin', 'name': 'Aston Martin Valkyrie', 'price': 50000000000, 'image': 'assets/cars/110.jpg'}, {'id': '111', 'brand': 'Aston Martin', 'name': 'Aston Martin DB12', 'price': 9000000000, 'image': 'assets/cars/111.jpg'}, {'id': '112', 'brand': 'Maserati', 'name': 'Maserati MC20', 'price': 8000000000, 'image': 'assets/cars/112.jpg'}, {'id': '113', 'brand': 'Maserati', 'name': 'Maserati GranTurismo', 'price': 6000000000, 'image': 'assets/cars/113.jpg'}, {'id': '114', 'brand': 'Lexus', 'name': 'Lexus LFA', 'price': 15000000000, 'image': 'assets/cars/114.jpg'}, {'id': '115', 'brand': 'Lexus', 'name': 'Lexus LC500', 'price': 5000000000, 'image': 'assets/cars/115.jpg'}, {'id': '116', 'brand': 'Lexus', 'name': 'Lexus RC F', 'price': 3500000000, 'image': 'assets/cars/116.jpg'}]

def rupiah(value):
    return "Rp" + f"{int(value):,}".replace(",", ".")

KV = r"""
<DarkButton@Button>:
    background_normal: ''
    background_down: ''
    background_color: (0.72,0.12,0.16,1) if self.state == 'normal' else (0.52,0.08,0.11,1)
    color: (1,1,1,1)
    bold: True
    size_hint_y: None
    height: dp(44)

<NavButton@Button>:
    background_normal: ''
    background_color: (0.12,0.14,0.18,1)
    color: (0.95,0.95,0.95,1)
    size_hint_y: None
    height: dp(42)

<RootScreen>:
    BoxLayout:
        orientation: 'vertical'
        padding: dp(12)
        spacing: dp(8)
        canvas.before:
            Color:
                rgba: (0.035,0.043,0.055,1)
            Rectangle:
                pos: self.pos
                size: self.size
        BoxLayout:
            size_hint_y: None
            height: dp(58)
            orientation: 'vertical'
            Label:
                text: 'LUXURY CAR SHOWROOM'
                color: (0.92,0.76,0.42,1)
                bold: True
                font_size: '20sp'
                halign: 'left'
                text_size: self.size
            Label:
                text: 'PREMIUM AUTOMOTIVE COLLECTION'
                color: (0.62,0.66,0.72,1)
                font_size: '10sp'
                halign: 'left'
                text_size: self.size
        BoxLayout:
            size_hint_y: None
            height: dp(44)
            spacing: dp(5)
            NavButton:
                text: 'KATALOG'
                on_release: app.show_catalog()
            NavButton:
                text: 'KERANJANG'
                on_release: app.show_cart()
            NavButton:
                text: 'RIWAYAT'
                on_release: app.show_history()
        ScreenManager:
            id: screens
            CatalogScreen:
                name: 'catalog'
            CartScreen:
                name: 'cart'
            HistoryScreen:
                name: 'history'
        Label:
            text: 'Harga simulasi • Data transaksi tersimpan di perangkat'
            size_hint_y: None
            height: dp(22)
            color: (0.48,0.52,0.58,1)
            font_size: '10sp'

<CatalogScreen>:
    BoxLayout:
        orientation: 'vertical'
        spacing: dp(7)
        TextInput:
            id: search
            hint_text: 'Cari nama mobil atau merek...'
            size_hint_y: None
            height: dp(44)
            multiline: False
            foreground_color: (1,1,1,1)
            hint_text_color: (0.55,0.58,0.63,1)
            background_normal: ''
            background_active: ''
            background_color: (0.12,0.14,0.18,1)
            padding: [dp(12), dp(12)]
            on_text: app.refresh_catalog()
        Spinner:
            id: brand_filter
            text: 'Semua merek'
            values: app.brands
            size_hint_y: None
            height: dp(42)
            background_normal: ''
            background_color: (0.16,0.18,0.22,1)
            color: (1,1,1,1)
            on_text: app.refresh_catalog()
        Label:
            id: count_label
            text: ''
            size_hint_y: None
            height: dp(22)
            color: (0.88,0.76,0.50,1)
            halign: 'left'
            text_size: self.size
        ScrollView:
            do_scroll_x: False
            GridLayout:
                id: car_grid
                cols: 1
                spacing: dp(8)
                padding: [0,0,0,dp(12)]
                size_hint_y: None
                height: self.minimum_height

<CartScreen>:
    BoxLayout:
        orientation: 'vertical'
        spacing: dp(8)
        Label:
            text: 'KERANJANG PEMBELIAN'
            color: (0.92,0.76,0.42,1)
            bold: True
            size_hint_y: None
            height: dp(32)
        ScrollView:
            GridLayout:
                id: cart_list
                cols: 1
                spacing: dp(6)
                size_hint_y: None
                height: self.minimum_height
        BoxLayout:
            size_hint_y: None
            height: dp(36)
            Label:
                text: 'Subtotal'
                color: (0.8,0.82,0.86,1)
            Label:
                id: subtotal
                text: 'Rp0'
                color: (1,1,1,1)
                bold: True
        BoxLayout:
            size_hint_y: None
            height: dp(36)
            Label:
                text: 'Diskon 10% (min. Rp50.000)'
                color: (0.8,0.82,0.86,1)
            Label:
                id: discount
                text: 'Rp0'
                color: (0.9,0.72,0.4,1)
        BoxLayout:
            size_hint_y: None
            height: dp(42)
            Label:
                text: 'TOTAL BAYAR'
                color: (1,1,1,1)
                bold: True
            Label:
                id: total
                text: 'Rp0'
                color: (0.92,0.76,0.42,1)
                bold: True
                font_size: '18sp'
        DarkButton:
            text: 'LANJUT PEMBAYARAN'
            on_release: app.checkout()

<HistoryScreen>:
    BoxLayout:
        orientation: 'vertical'
        spacing: dp(8)
        Label:
            text: 'RIWAYAT TRANSAKSI'
            color: (0.92,0.76,0.42,1)
            bold: True
            size_hint_y: None
            height: dp(32)
        ScrollView:
            GridLayout:
                id: history_list
                cols: 1
                spacing: dp(8)
                size_hint_y: None
                height: self.minimum_height

"""

class RootScreen(Screen):
    pass
class CatalogScreen(Screen):
    pass
class CartScreen(Screen):
    pass
class HistoryScreen(Screen):
    pass

class CarCard(BoxLayout):
    def __init__(self, car, **kwargs):
        super().__init__(orientation='horizontal', size_hint_y=None, height=dp(112),
                         padding=dp(8), spacing=dp(9), **kwargs)
        with self.canvas.before:
            from kivy.graphics import Color, RoundedRectangle
            Color(0.105,0.12,0.15,1)
            self.bg = RoundedRectangle(pos=self.pos, size=self.size, radius=[dp(10)])
        self.bind(pos=self._update_bg, size=self._update_bg)
        img_path = os.path.join(os.path.dirname(__file__), car["image"])
        if os.path.exists(img_path):
            self.add_widget(Image(source=img_path, size_hint_x=None, width=dp(112), allow_stretch=True, keep_ratio=True))
        else:
            placeholder = BoxLayout(size_hint_x=None, width=dp(112), orientation='vertical',
                                    padding=dp(5))
            with placeholder.canvas.before:
                from kivy.graphics import Color, RoundedRectangle
                Color(0.18,0.20,0.24,1)
                placeholder.bg = RoundedRectangle(pos=placeholder.pos, size=placeholder.size, radius=[dp(8)])
            placeholder.bind(pos=lambda w,v: setattr(w.bg,'pos',w.pos), size=lambda w,v: setattr(w.bg,'size',w.size))
            placeholder.add_widget(Label(text='LUXURY\\nCAR', color=(0.9,0.74,0.42,1), bold=True, font_size='13sp'))
            self.add_widget(placeholder)
        info = BoxLayout(orientation='vertical', spacing=dp(3))
        info.add_widget(Label(text=car["brand"].upper(), color=(0.9,0.72,0.4,1),
                              font_size='10sp', bold=True, halign='left', valign='middle',
                              size_hint_y=None, height=dp(18), text_size=(None,None)))
        info.add_widget(Label(text=car["name"], color=(1,1,1,1), bold=True,
                              font_size='13sp', halign='left', valign='middle',
                              text_size=(dp(175),None)))
        info.add_widget(Label(text=rupiah(car["price"]), color=(0.76,0.79,0.83,1),
                              font_size='12sp', halign='left'))
        add = Button(text='TAMBAH', size_hint_y=None, height=dp(34),
                     background_normal='', background_color=(0.72,0.12,0.16,1),
                     color=(1,1,1,1), bold=True)
        add.bind(on_release=lambda *_: App.get_running_app().add_to_cart(car))
        info.add_widget(add)
        self.add_widget(info)
    def _update_bg(self, *_):
        self.bg.pos = self.pos
        self.bg.size = self.size

class ShowroomApp(App):
    brands = sorted(set(c["brand"] for c in CATALOG))
    def build(self):
        self.title = "Luxury Car Showroom"
        self.cart = {}
        self.db_path = os.path.join(self.user_data_dir, "showroom.db")
        self.init_db()
        Builder.load_string(KV)
        root = RootScreen()
        self.root_widget = root
        # Jadwalkan refresh setelah Kivy memasang root dan seluruh ID widget.
        Clock.schedule_once(self.initial_refresh, 0.2)
        return root

    def initial_refresh(self, *_):
        self.refresh_catalog()
        self.refresh_cart()
        self.refresh_history()

    def init_db(self):
        con = sqlite3.connect(self.db_path)
        con.execute("""CREATE TABLE IF NOT EXISTS transactions
            (id INTEGER PRIMARY KEY AUTOINCREMENT, created TEXT, total INTEGER,
             cash INTEGER, change_amount INTEGER, items TEXT, pdf_path TEXT)""")
        con.commit()
        con.close()

    def refresh_catalog(self, *_):
        if not self.root:
            return
        screen = self.root.ids.screens.get_screen('catalog')
        if 'car_grid' not in screen.ids:
            return
        query = screen.ids.search.text.lower().strip()
        brand = screen.ids.brand_filter.text
        filtered = [c for c in CATALOG
                    if (brand == 'Semua merek' or c['brand'] == brand)
                    and (query in c['name'].lower() or query in c['brand'].lower())]
        grid = screen.ids.car_grid
        grid.clear_widgets()
        screen.ids.count_label.text = f"{len(filtered)} MOBIL DITEMUKAN"
        for car in filtered:
            grid.add_widget(CarCard(car))

    def show_catalog(self):
        self.root.ids.screens.current = 'catalog'
    def show_cart(self):
        self.refresh_cart()
        self.root.ids.screens.current = 'cart'
    def show_history(self):
        self.refresh_history()
        self.root.ids.screens.current = 'history'

    def add_to_cart(self, car):
        key = car["id"]
        if key not in self.cart:
            self.cart[key] = {"car": car, "qty": 0}
        self.cart[key]["qty"] += 1
        self.toast(f'{car["name"]} ditambahkan ke keranjang')
        self.refresh_cart()

    def toast(self, message):
        content = Label(text=message, color=(1,1,1,1))
        popup = Popup(title='Luxury Car Showroom', content=content,
                      size_hint=(0.85,0.22), auto_dismiss=True)
        popup.open()

    def totals(self):
        subtotal = sum(v["car"]["price"] * v["qty"] for v in self.cart.values())
        discount = int(subtotal * 0.10) if subtotal >= 50000 else 0
        return subtotal, discount, subtotal-discount

    def refresh_cart(self):
        if not self.root:
            return
        screen = self.root.ids.screens.get_screen('cart')
        grid = screen.ids.cart_list
        grid.clear_widgets()
        if not self.cart:
            grid.add_widget(Label(text='Keranjang masih kosong', color=(0.7,0.72,0.76,1),
                                  size_hint_y=None, height=dp(55)))
        for key, entry in list(self.cart.items()):
            car, qty = entry["car"], entry["qty"]
            row = BoxLayout(size_hint_y=None, height=dp(74), spacing=dp(5),
                            padding=dp(5))
            with row.canvas.before:
                from kivy.graphics import Color, RoundedRectangle
                Color(0.105,0.12,0.15,1)
                row.bg = RoundedRectangle(pos=row.pos, size=row.size, radius=[dp(8)])
            row.bind(pos=lambda w,v: setattr(w.bg,'pos',w.pos), size=lambda w,v: setattr(w.bg,'size',w.size))
            labels = BoxLayout(orientation='vertical')
            labels.add_widget(Label(text=car["name"], color=(1,1,1,1), bold=True,
                                    halign='left', text_size=(dp(180),None)))
            labels.add_widget(Label(text=f'{qty} unit • {rupiah(car["price"]*qty)}',
                                    color=(0.8,0.82,0.85,1), font_size='11sp',
                                    halign='left'))
            row.add_widget(labels)
            minus = Button(text='−', size_hint_x=None, width=dp(38),
                           background_normal='', background_color=(0.25,0.28,0.33,1))
            minus.bind(on_release=lambda _, k=key: self.change_qty(k,-1))
            plus = Button(text='+', size_hint_x=None, width=dp(38),
                          background_normal='', background_color=(0.72,0.12,0.16,1))
            plus.bind(on_release=lambda _, k=key: self.change_qty(k,1))
            row.add_widget(minus); row.add_widget(plus)
            grid.add_widget(row)
        subtotal, discount, total = self.totals()
        screen.ids.subtotal.text = rupiah(subtotal)
        screen.ids.discount.text = "-" + rupiah(discount)
        screen.ids.total.text = rupiah(total)

    def change_qty(self, key, delta):
        if key not in self.cart:
            return
        self.cart[key]["qty"] += delta
        if self.cart[key]["qty"] <= 0:
            del self.cart[key]
        self.refresh_cart()

    def checkout(self):
        if not self.cart:
            self.toast("Keranjang masih kosong")
            return
        subtotal, discount, total = self.totals()
        box = BoxLayout(orientation='vertical', spacing=dp(10), padding=dp(12))
        box.add_widget(Label(text=f'Total pembayaran: {rupiah(total)}',
                             color=(1,1,1,1), size_hint_y=None, height=dp(35)))
        cash = TextInput(hint_text='Masukkan uang tunai (angka saja)',
                         input_filter='int', multiline=False, size_hint_y=None,
                         height=dp(46), background_color=(0.15,0.17,0.21,1),
                         foreground_color=(1,1,1,1))
        box.add_widget(cash)
        result = Label(text='', color=(1,0.55,0.5,1), size_hint_y=None, height=dp(30))
        box.add_widget(result)
        buttons = BoxLayout(size_hint_y=None, height=dp(44), spacing=dp(8))
        popup = Popup(title='Pembayaran', content=box, size_hint=(0.9,0.42))
        pay = Button(text='BAYAR', background_normal='', background_color=(0.72,0.12,0.16,1))
        cancel = Button(text='BATAL', background_normal='', background_color=(0.25,0.28,0.33,1))
        buttons.add_widget(pay); buttons.add_widget(cancel); box.add_widget(buttons)
        cancel.bind(on_release=popup.dismiss)
        def do_pay(*_):
            try:
                amount = int(cash.text)
            except:
                result.text = 'Masukkan nominal pembayaran.'
                return
            if amount < total:
                result.text = 'Uang kurang: ' + rupiah(total-amount)
                return
            change = amount-total
            items = [{"id":v["car"]["id"], "name":v["car"]["name"],
                      "brand":v["car"]["brand"], "price":v["car"]["price"],
                      "qty":v["qty"]} for v in self.cart.values()]
            created = datetime.datetime.now().strftime("%d-%m-%Y %H:%M:%S")
            pdf_path = self.make_receipt_pdf(created, items, subtotal, discount, total, amount, change)
            con = sqlite3.connect(self.db_path)
            con.execute("INSERT INTO transactions(created,total,cash,change_amount,items,pdf_path) VALUES(?,?,?,?,?,?)",
                        (created,total,amount,change,json.dumps(items),pdf_path))
            con.commit(); con.close()
            self.cart.clear()
            popup.dismiss()
            self.refresh_cart(); self.refresh_history()
            self.show_history()
            self.toast("Pembayaran berhasil. PDF struk tersimpan di folder aplikasi.")
        pay.bind(on_release=do_pay)
        popup.open()

    def make_receipt_pdf(self, created, items, subtotal, discount, total, cash, change):
        # PDF sederhana satu halaman, memakai font standar PDF (Helvetica).
        path = os.path.join(self.user_data_dir, "struk_" + datetime.datetime.now().strftime("%Y%m%d_%H%M%S") + ".pdf")
        lines = ["LUXURY CAR SHOWROOM", "STRUK PEMBAYARAN", "Waktu: " + created, "-"*48]
        for item in items:
            lines.append(item["name"])
            lines.append(f'{item["qty"]} x {rupiah(item["price"])} = {rupiah(item["price"]*item["qty"])}')
        lines += ["-"*48, "Subtotal: " + rupiah(subtotal), "Diskon: " + rupiah(discount),
                  "TOTAL: " + rupiah(total), "Tunai: " + rupiah(cash),
                  "Kembalian: " + rupiah(change), "", "Terima kasih."]
        def pdf_escape(s):
            return str(s).replace("\\","\\\\").replace("(","\\(").replace(")","\\)")
        commands = ["BT", "/F1 10 Tf", "50 790 Td", "14 TL"]
        for i, line in enumerate(lines):
            if i:
                commands.append("T*")
            commands.append("(" + pdf_escape(line) + ") Tj")
        commands.append("ET")
        stream = "\n".join(commands).encode("latin-1", "replace")
        objects = [
            b"<< /Type /Catalog /Pages 2 0 R >>",
            b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
            b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 595 842] /Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>",
            b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
            b"<< /Length " + str(len(stream)).encode() + b" >>\nstream\n" + stream + b"\nendstream"
        ]
        data = bytearray(b"%PDF-1.4\n")
        offsets = [0]
        for idx,obj in enumerate(objects,1):
            offsets.append(len(data))
            data.extend(f"{idx} 0 obj\n".encode()+obj+b"\nendobj\n")
        xref = len(data)
        data.extend(f"xref\n0 {len(offsets)}\n0000000000 65535 f \n".encode())
        for off in offsets[1:]:
            data.extend(f"{off:010d} 00000 n \n".encode())
        data.extend(f"trailer\n<< /Size {len(offsets)} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF".encode())
        with open(path,"wb") as f: f.write(data)
        return path

    def refresh_history(self):
        if not self.root:
            return
        screen = self.root.ids.screens.get_screen('history')
        grid = screen.ids.history_list
        grid.clear_widgets()
        con = sqlite3.connect(self.db_path)
        rows = con.execute("SELECT id,created,total,cash,change_amount,pdf_path FROM transactions ORDER BY id DESC").fetchall()
        con.close()
        if not rows:
            grid.add_widget(Label(text='Belum ada transaksi.', color=(0.7,0.72,0.76,1),
                                  size_hint_y=None, height=dp(55)))
        for tid, created, total, cash, change, pdf in rows:
            card = BoxLayout(orientation='vertical', size_hint_y=None, height=dp(105),
                             padding=dp(9), spacing=dp(3))
            with card.canvas.before:
                from kivy.graphics import Color, RoundedRectangle
                Color(0.105,0.12,0.15,1)
                card.bg = RoundedRectangle(pos=card.pos, size=card.size, radius=[dp(8)])
            card.bind(pos=lambda w,v: setattr(w.bg,'pos',w.pos), size=lambda w,v: setattr(w.bg,'size',w.size))
            card.add_widget(Label(text=f'Transaksi #{tid} • {created}', color=(0.9,0.74,0.42,1),
                                  halign='left'))
            card.add_widget(Label(text=f'Total {rupiah(total)} • Tunai {rupiah(cash)} • Kembali {rupiah(change)}',
                                  color=(1,1,1,1), font_size='11sp', halign='left'))
            card.add_widget(Label(text='PDF: ' + os.path.basename(pdf),
                                  color=(0.65,0.69,0.74,1), font_size='10sp', halign='left'))
            grid.add_widget(card)

if __name__ == '__main__':
    ShowroomApp().run()
