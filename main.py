from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout
from kivy.clock import Clock
from kivy.core.window import Window
import asyncio
import threading

# Android-специфичные импорты (работают только на устройстве)
try:
    from android.permissions import request_permissions, Permission
    from android import api_version
    ANDROID = True
except ImportError:
    ANDROID = False


class BLEScannerApp(App):
    def build(self):
        self.title = "BLE Scanner"
        Window.clearcolor = (0.1, 0.1, 0.15, 1)  # Темный фон
        
        # Главный контейнер
        self.root_layout = BoxLayout(orientation='vertical', padding=20, spacing=15)
        
        # Заголовок
        self.header = Label(
            text='[b]BLE Сканер устройств[/b]',
            markup=True,
            font_size='22sp',
            size_hint_y=0.1,
            color=(0.3, 0.8, 1, 1)
        )
        
        # Статус
        self.status = Label(
            text='Нажмите кнопку для поиска',
            size_hint_y=0.08,
            color=(0.9, 0.9, 0.9, 1)
        )
        
        # Кнопка сканирования
        self.scan_btn = Button(
            text='🔍 Начать сканирование',
            size_hint_y=0.1,
            background_color=(0.2, 0.6, 1, 1),
            font_size='18sp'
        )
        self.scan_btn.bind(on_press=self.start_scan)
        
        # Список устройств
        self.scroll = ScrollView(size_hint=(1, 0.7))
        self.devices_layout = GridLayout(
            cols=1, size_hint_y=None, spacing=5, padding=10
        )
        self.devices_layout.bind(minimum_height=self.devices_layout.setter('height'))
        self.scroll.add_widget(self.devices_layout)
        
        # Сборка интерфейса
        self.root_layout.add_widget(self.header)
        self.root_layout.add_widget(self.status)
        self.root_layout.add_widget(self.scan_btn)
        self.root_layout.add_widget(self.scroll)
        
        # Запрос разрешений при старте (только на Android)
        if ANDROID:
            self.request_android_permissions()
        
        return self.root_layout
    
    def request_android_permissions(self):
        """Запрос разрешений для Android"""
        # Для Android 12+ (API 31+) нужны новые разрешения
        if api_version >= 31:
            permissions = [
                Permission.BLUETOOTH_SCAN,
                Permission.BLUETOOTH_CONNECT,
                Permission.ACCESS_FINE_LOCATION,
            ]
        else:
            permissions = [
                Permission.BLUETOOTH,
                Permission.BLUETOOTH_ADMIN,
                Permission.ACCESS_FINE_LOCATION,
            ]
        
        def callback(permissions, results):
            if all(results):
                self.status.text = '✓ Разрешения получены'
            else:
                self.status.text = '✗ Отказано в разрешениях!'
        
        request_permissions(permissions, callback)
    
    def start_scan(self, instance):
        """Запуск сканирования в отдельном потоке"""
        self.status.text = '⏳ Сканирование...'
        self.devices_layout.clear_widgets()
        self.scan_btn.disabled = True
        
        # Запускаем asyncio в отдельном потоке, чтобы не блокировать UI
        thread = threading.Thread(target=self._run_scan_async, daemon=True)
        thread.start()
    
    def _run_scan_async(self):
        """Асинхронная функция сканирования"""
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        try:
            loop.run_until_complete(self._scan_ble())
        except Exception as e:
            Clock.schedule_once(lambda dt: self._show_error(str(e)), 0)
        finally:
            loop.close()
            Clock.schedule_once(lambda dt: setattr(self.scan_btn, 'disabled', False), 0)
    
    async def _scan_ble(self):
        """Сама функция сканирования через bleak"""
        from bleak import BleakScanner
        
        devices = await BleakScanner.discover(timeout=5.0)
        
        if not devices:
            Clock.schedule_once(
                lambda dt: setattr(self.status, 'text', 'Устройства не найдены'), 0
            )
            return
        
        # Обновляем UI из главного потока Kivy
        Clock.schedule_once(lambda dt: self._update_status(len(devices)), 0)
        
        for device in devices:
            name = device.name or "Unknown"
            address = device.address
            Clock.schedule_once(
                lambda dt, n=name, a=address: self._add_device(n, a), 0
            )
    
    def _update_status(self, count):
        self.status.text = f'✓ Найдено устройств: {count}'
    
    def _add_device(self, name, address):
        """Добавление устройства в список"""
        item = Label(
            text=f'[b]{name}[/b]\n[size=14sp][color=888888]{address}[/color][/size]',
            markup=True,
            size_hint_y=None,
            height=70,
            color=(1, 1, 1, 1),
            halign='left',
            valign='middle'
        )
        item.bind(size=item.setter('text_size'))
        self.devices_layout.add_widget(item)
    
    def _show_error(self, error):
        self.status.text = f'Ошибка: {error}'


if __name__ == '__main__':
    BLEScannerApp().run()
