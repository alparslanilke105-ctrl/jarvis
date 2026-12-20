import math
from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.graphics import Color, Ellipse, Line, RoundedRectangle
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.textinput import TextInput
from kivy.uix.screenmanager import Screen, ScreenManager, FadeTransition

BG = (0.012, 0.027, 0.060, 1)
CYAN = (0.25, 0.86, 1, 1)
PALE = (0.78, 0.91, 1, 1)
MUTED = (0.43, 0.65, 0.78, 1)
PANEL = (0.025, 0.085, 0.13, 1)

Window.clearcolor = BG


def make_label(text, size=14, color=PALE, height=None, markup=False):
    w = Label(text=text, font_size=f"{size}sp", color=color, markup=markup,
              halign="left", valign="middle", size_hint_y=None)
    if height is not None:
        w.height = dp(height)
    w.bind(size=lambda obj, *_: setattr(obj, "text_size", (obj.width, None)))
    return w


def make_button(text, callback, height=48):
    b = Button(text=text, size_hint_y=None, height=dp(height),
               background_normal="", background_down="",
               background_color=(0.025, 0.25, 0.37, 1),
               color=PALE, font_size="14sp")
    b.bind(on_release=callback)
    return b


class Hologram(FloatLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.phase = 0.0
        self.emblem = Label(
            text="[b]◆[/b]\n[b]J A R V I S[/b]", markup=True,
            color=CYAN, font_size="25sp", halign="center", valign="middle",
            size_hint=(1, 1), pos_hint={"center_x": .5, "center_y": .5})
        self.add_widget(self.emblem)
        Clock.schedule_interval(self.animate, 1 / 30)

    def animate(self, dt):
        self.phase += dt
        self.canvas.before.clear()
        with self.canvas.before:
            cx, cy = self.center
            r = min(self.width, self.height) * .37
            Color(.02, .20, .29, .25)
            Ellipse(pos=(cx-r, cy-r), size=(2*r, 2*r))
            Color(.10, .72, .95, .85)
            Line(circle=(cx, cy, r), width=1.4)
            Color(.10, .55, .82, .65)
            Line(circle=(cx, cy, r*.78), width=1)
            Color(.08, .38, .58, .5)
            Line(circle=(cx, cy, r*.60), width=.7)
            for i in range(4):
                a = self.phase * (.55 if i % 2 == 0 else -.4) + i * math.pi/2
                x1, y1 = cx + math.cos(a)*r*.88, cy + math.sin(a)*r*.88
                x2, y2 = cx + math.cos(a+.34)*r*.88, cy + math.sin(a+.34)*r*.88
                Color(.25, .90, 1, 1)
                Line(points=[x1, y1, x2, y2], width=3)


class HomeScreen(Screen):
    def __init__(self, app, **kwargs):
        super().__init__(name="home", **kwargs)
        self.app_ref = app
        root = BoxLayout(orientation="vertical", padding=dp(16), spacing=dp(8))
        root.add_widget(make_label("[b]J.A.R.V.I.S[/b]  |  PERSONAL AI", 20, CYAN, 38, True))
        self.status = make_label("SİSTEM HAZIR • AI BAĞLANTISI KURULMADI", 11, MUTED, 26)
        root.add_widget(self.status)
        root.add_widget(Hologram(size_hint_y=.43))
        self.summary = make_label(
            "Çevrimiçi: Qwen API (henüz bağlanmadı)\\n"
            "Çevrimdışı: Yerel model (henüz kurulmadı)", 13, PALE, 58)
        root.add_widget(self.summary)

        root.add_widget(make_button("SOHBETİ AÇ", lambda *_: app_ref_switch(self, "chat")))
        root.add_widget(make_button("ÖZELLİKLER", lambda *_: app_ref_switch(self, "features")))
        root.add_widget(make_button("AYARLAR / GİZLİLİK", lambda *_: app_ref_switch(self, "settings")))
        root.add_widget(make_button("ACİL DURDUR", self.emergency, 44))
        root.add_widget(make_label(
            "Mikrofon ve kamera kapalı. Bu sürüm arayüz prototipidir.",
            10, MUTED, 28))
        self.add_widget(root)

    def emergency(self, *_):
        self.app_ref.emergency_stop()
        self.status.text = "ACİL DURDURMA • TÜM OTURUMLAR DURDURULDU"
        self.summary.text = "Mikrofon/kamera entegrasyonu henüz yok; hiçbir kayıt yapılmıyor."


def app_ref_switch(screen, name):
    screen.manager.current = name


class ChatScreen(Screen):
    def __init__(self, app, **kwargs):
        super().__init__(name="chat", **kwargs)
        self.app_ref = app
        root = BoxLayout(orientation="vertical", padding=dp(14), spacing=dp(8))
        root.add_widget(make_label("[b]JARVIS • SOHBET[/b]", 19, CYAN, 38, True))
        self.log = Label(
            text="JARVIS: Sistem arayüzü hazır.\\n"
                 "Henüz Qwen API veya yerel model bağlanmadı.\\n"
                 "Bağlantı kurulmadan gerçek yapay zekâ yanıtı veremem.",
            color=PALE, font_size="13sp", halign="left", valign="top",
            size_hint_y=None)
        self.log.bind(width=lambda obj, w: setattr(obj, "text_size", (w, None)),
                      texture_size=lambda obj, size: setattr(obj, "height", size[1] + dp(20)))
        scroll = ScrollView()
        scroll.add_widget(self.log)
        root.add_widget(scroll)
        self.entry = TextInput(
            hint_text="Mesajını yaz...", multiline=True, size_hint_y=None,
            height=dp(88), background_color=(.025, .07, .11, 1),
            foreground_color=PALE, cursor_color=CYAN, hint_text_color=MUTED,
            padding=dp(10))
        root.add_widget(self.entry)
        root.add_widget(make_button("GÖNDER", self.send, 46))
        root.add_widget(make_button("GERİ", lambda *_: app_ref_switch(self, "home"), 42))
        self.add_widget(root)

    def send(self, *_):
        message = self.entry.text.strip()
        if not message:
            return
        self.log.text += f"\\n\\nSEN: {message}\\nJARVIS: Şu anda yapay zekâ motoru bağlı değil. Qwen bağlantısını kurduğumuzda burada yanıt vereceğim."
        self.entry.text = ""


class FeaturesScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(name="features", **kwargs)
        root = BoxLayout(orientation="vertical", padding=dp(14), spacing=dp(8))
        root.add_widget(make_label("[b]MODÜLLER[/b]", 19, CYAN, 38, True))
        sc = ScrollView()
        items = GridLayout(cols=1, spacing=dp(6), size_hint_y=None)
        items.bind(minimum_height=items.setter("height"))
        modules = [
            ("Qwen çevrimiçi beyin", "API sağlayıcısı ve ücretsiz kota doğrulanacak"),
            ("Yerel çevrimdışı beyin", "A21 için küçük, 4-bit model araştırılacak"),
            ("Canlı çeviri", "Dil ve konuşma servisleri bağlanacak"),
            ("Kodlama asistanı", "AI motoru bağlantısını bekliyor"),
            ("Navigasyon", "Harita/veri kaynağı ve konum izni gerekli"),
            ("Hava durumu", "Ücretsiz veri kaynağı ve internet gerekli"),
            ("Güvenlik merkezi", "İzin ve cihaz kontrolleri eklenecek"),
            ("Proaktif asistan", "Kullanıcı tarafından açılıp kapatılabilecek"),
            ("Acil durdurma", "Şimdilik uygulama oturumunu durdurur"),
        ]
        for title, detail in modules:
            card = BoxLayout(orientation="vertical", padding=dp(10), spacing=dp(2),
                             size_hint_y=None, height=dp(68))
            with card.canvas.before:
                Color(*PANEL)
                rect = RoundedRectangle(pos=card.pos, size=card.size, radius=[dp(8)])
            card.bind(pos=lambda obj, *_: setattr(rect, "pos", obj.pos),
                      size=lambda obj, *_: setattr(rect, "size", obj.size))
            card.add_widget(make_label(f"[b]{title}[/b]", 13, CYAN, 25, True))
            card.add_widget(make_label(detail, 10, MUTED, 25))
            items.add_widget(card)
        sc.add_widget(items)
        root.add_widget(sc)
        root.add_widget(make_button("GERİ", lambda *_: app_ref_switch(self, "home"), 42))
        self.add_widget(root)


class SettingsScreen(Screen):
    def __init__(self, app, **kwargs):
        super().__init__(name="settings", **kwargs)
        self.app_ref = app
        root = BoxLayout(orientation="vertical", padding=dp(14), spacing=dp(9))
        root.add_widget(make_label("[b]AYARLAR & GİZLİLİK[/b]", 19, CYAN, 38, True))
        root.add_widget(make_label("AI modu: ÜCRETSİZ ÖNCELİKLİ", 14, PALE, 32))
        root.add_widget(make_label("Çevrimiçi: Qwen API — henüz yapılandırılmadı", 12, MUTED, 40))
        root.add_widget(make_label("Çevrimdışı: Yerel Qwen — henüz indirilmedi", 12, MUTED, 40))
        root.add_widget(make_label("Ücretli API'ye otomatik geçiş: KAPALI", 12, CYAN, 36))
        root.add_widget(make_label(
            "Gizlilik:\\n• Mikrofon varsayılan olarak kapalı.\\n"
            "• Kamera varsayılan olarak kapalı.\\n"
            "• Uygulama kapalıyken dinleme yok.\\n"
            "• API anahtarı bu prototipte istenmez veya saklanmaz.",
            12, PALE, 150))
        root.add_widget(make_button("ACİL DURDUR", lambda *_: app.emergency_stop(), 46))
        root.add_widget(make_button("GERİ", lambda *_: app_ref_switch(self, "home"), 42))
        self.add_widget(root)


class JarvisApp(App):
    def build(self):
        self.title = "JARVIS"
        self.manager = ScreenManager(transition=FadeTransition(duration=.18))
        self.manager.add_widget(HomeScreen(self))
        self.manager.add_widget(ChatScreen(self))
        self.manager.add_widget(FeaturesScreen())
        self.manager.add_widget(SettingsScreen(self))
        return self.manager

    def emergency_stop(self):
        # No microphone, camera, or background service is active in this prototype.
        self.manager.current = "home"


if __name__ == "__main__":
    JarvisApp().run()
