import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, TextBox, Button

import tkinter as tk
from tkinter import ttk



interface_elements = {
    'en': {
        'language_name': 'English',
        'title': 'Lissajous curve',
        'frequency_x_text_box': 'Frequency x',
        'frequency_y_text_box': 'Frequency y',
        'frequency_label': 'Hz',

        'settings': 'Settings'
    },

    'pl': {
        'language_name': 'Polski',
        'title': 'Krzywa Lissajous',
        'frequency_x_text_box': 'Częstotliwość x',
        'frequency_y_text_box': 'Częstotliwość y',
        'frequency_label': 'Hz',

        'settings': 'Ustawienia'

    }


}

language = 'pl'



fig, ax = plt.subplots()


fig.subplots_adjust(bottom=0.6)

plt.plot([1, 2, 3], [1, 4, 9])


plt.get_current_fig_manager().set_window_title(interface_elements[language]['title'])



ax_text_box_x = fig.add_axes([0.2, 0.2, 0.1, 0.05])
ax_text_box_y = fig.add_axes([0.2, 0.1, 0.1, 0.05])
ax_settings_button = fig.add_axes([0.7, 0.025, 0.2, 0.04])

text_box_frequency_x = TextBox(ax_text_box_x, interface_elements[language]['frequency_x_text_box'])
text_box_frequency_y = TextBox(ax_text_box_y, interface_elements[language]['frequency_y_text_box'])

fig.text(0.3, 0.2, interface_elements[language]['frequency_label'])
fig.text(0.3, 0.1, interface_elements[language]['frequency_label'])


settings_button = Button(ax_settings_button, interface_elements[language]['settings'], hovercolor='0.975')


languages = list(interface_elements.keys())

language_names = [
    interface_elements[code]['language_name']
    for code in languages
]



def open_settings(event):

    settings_window = tk.Toplevel()
    settings_window.title(interface_elements[language]['settings'])
    settings_window.geometry('300x250')

    language_select = ttk.Combobox(
        settings_window,
        values=language_names,
        state='readonly'
    )

    language_select.current(languages.index(language))

    language_select.pack()

    language_select.bind(
        '<<ComboboxSelected>>',
        update_interface
    )




def update_interface(event):
    selected_language = event.widget.get()

    global language

    for code, elements in interface_elements.items():
        if elements['language_name'] == selected_language:
            if code == language:
                return

            language = code
            break

    print(language)

    settings_button.label.set_text(
        interface_elements[language]['settings']
    )

    plt.get_current_fig_manager().set_window_title(interface_elements[language]['title'])
    event.widget.winfo_toplevel().title(interface_elements[language]['settings'])

    fig.canvas.draw_idle()




settings_button.on_clicked(open_settings)



plt.show()

