import pandas as pd
import os
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.gridlayout import GridLayout

def get_score(name):
    n = str(name).lower()
    score = 0
    keywords = ['باراسيتامول','paracetamol','ديكلوفيناك','diclofenac','اوجمنتين','augmentin','اموكسيسيلين','amoxicillin','سيبروفلوكساسين','ciprofloxacin','ميتفورمين','metformin','اوميبرازول','omeprazole','لوراتادين','loratadine','سيتيريزين','cetirizine','ايبوبروفين','ibuprofen','كيتوبروفين','ketoprofen','هيدروكورتيزون','hydrocortisone','فيتامين','vitamin','كالسيوم','calcium','حديد','iron','زنك','zinc','اوميجا','omega','مضاد','antibiotic']
    for k in keywords:
        if k in n:
            score += 10
    return score

def load_and_clean():
    # دور على الملف جنب التطبيق
    base = os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else '.'
    path = os.path.join(base, 'Sheet.xlsx')
    if not os.path.exists(path):
        path = 'Sheet.xlsx'
    df = pd.read_excel(path)
    df.columns = [str(c).strip() for c in df.columns]
    df = df.dropna(how='all')
    # عمود الشركة والصنف - هنحاول نلاقيهم بالاسم
    comp_col = df.columns[0]
    item_col = df.columns[1] if len(df.columns) > 1 else df.columns[0]
    for c in df.columns:
        if 'شرك' in c or 'comp' in c.lower():
            comp_col = c
        if 'صنف' in c or 'item' in c.lower() or 'دواء' in c or 'prod' in c.lower():
            item_col = c
    df[comp_col] = df[comp_col].astype(str).str.strip()
    df[item_col] = df[item_col].astype(str).str.strip()
    df = df[df[item_col] != 'nan']
    df = df.drop_duplicates(subset=[comp_col, item_col])
    df['Score'] = df[item_col].apply(get_score)
    df = df.sort_values(by=['Score'], ascending=False)
    return df, comp_col, item_col

class WardApp(App):
    def build(self):
        self.df, self.comp_col, self.item_col = load_and_clean()
        layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        layout.add_widget(Label(text='Ward by Zizo - بحث شركات', size_hint_y=None, height=40))
        self.search = TextInput(hint_text='اكتب اسم الشركة...', multiline=False, size_hint_y=None, height=50)
        self.search.bind(text=self.on_search)
        layout.add_widget(self.search)
        self.scroll = ScrollView()
        self.grid = GridLayout(cols=1, size_hint_y=None, spacing=5)
        self.grid.bind(minimum_height=self.grid.setter('height'))
        self.scroll.add_widget(self.grid)
        layout.add_widget(self.scroll)
        self.show_all()
        return layout

    def show_all(self):
        self.grid.clear_widgets()
        for _, row in self.df.iterrows():
            txt = f"{row[self.comp_col]} - {row[self.item_col]}"
            self.grid.add_widget(Label(text=txt, size_hint_y=None, height=30))

    def on_search(self, instance, value):
        self.grid.clear_widgets()
        q = value.strip().lower()
        if not q:
            self.show_all()
            return
        filtered = self.df[self.df[self.comp_col].astype(str).str.lower().str.contains(q, na=False)]
        for _, row in filtered.iterrows():
            txt = f"{row[self.comp_col]} - {row[self.item_col]}"
            self.grid.add_widget(Label(text=txt, size_hint_y=None, height=30))

if __name__ == '__main__':
    WardApp().run()