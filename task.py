import tkinter as tk
from tkinter import ttk
import psutil
import GPUtil
import threading
import time
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np
import collections

class SystemMonitor:
    def __init__(self, root):
        self.root = root
        self.root.title("System Performance Monitor")
        self.root.geometry("1200x800")
        
        # Data untuk grafik (menyimpan 60 data point - 1 menit)
        self.data_points = 60
        self.times = collections.deque(maxlen=self.data_points)
        self.cpu_data = collections.deque([0]*self.data_points, maxlen=self.data_points)
        self.ram_data = collections.deque([0]*self.data_points, maxlen=self.data_points)
        self.disk_data = collections.deque([0]*self.data_points, maxlen=self.data_points)
        self.gpu_data = collections.deque([0]*self.data_points, maxlen=self.data_points)
        self.wifi_data = collections.deque([0]*self.data_points, maxlen=self.data_points)
        self.ethernet_data = collections.deque([0]*self.data_points, maxlen=self.data_points)

        # Setup grafik
        self.setup_graphs()
        
        # Mulai monitoring
        self.running = True
        self.monitor_thread = threading.Thread(target=self.update_data)
        self.monitor_thread.start()

    def setup_graphs(self):
        # Membuat figure dengan 6 subplot
        self.fig = Figure(figsize=(12, 8))
        self.fig.subplots_adjust(hspace=0.5)
        
        # CPU
        self.ax1 = self.fig.add_subplot(321)
        self.cpu_line, = self.ax1.plot([], [], 'b-', label='CPU Usage')
        self.ax1.set_title('CPU Usage (%)')
        self.ax1.set_ylim(0, 100)
        self.ax1.grid(True)

        # RAM
        self.ax2 = self.fig.add_subplot(322)
        self.ram_line, = self.ax2.plot([], [], 'g-', label='RAM Usage')
        self.ax2.set_title('RAM Usage (%)')
        self.ax2.set_ylim(0, 100)
        self.ax2.grid(True)

        # Disk
        self.ax3 = self.fig.add_subplot(323)
        self.disk_line, = self.ax3.plot([], [], 'r-', label='Disk Usage')
        self.ax3.set_title('Disk Usage (%)')
        self.ax3.set_ylim(0, 100)
        self.ax3.grid(True)

        # GPU
        self.ax4 = self.fig.add_subplot(324)
        self.gpu_line, = self.ax4.plot([], [], 'm-', label='GPU Usage')
        self.ax4.set_title('GPU Usage (%)')
        self.ax4.set_ylim(0, 100)
        self.ax4.grid(True)

        # WiFi
        self.ax5 = self.fig.add_subplot(325)
        self.wifi_line, = self.ax5.plot([], [], 'c-', label='WiFi Speed')
        self.ax5.set_title('WiFi Speed (Mbps)')
        self.ax5.set_ylim(0, 100)
        self.ax5.grid(True)

        # Ethernet
        self.ax6 = self.fig.add_subplot(326)
        self.ethernet_line, = self.ax6.plot([], [], 'y-', label='Ethernet Speed')
        self.ax6.set_title('Ethernet Speed (Mbps)')
        self.ax6.set_ylim(0, 100)
        self.ax6.grid(True)

        # Menambahkan canvas ke window
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.root)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

    def get_network_speed(self, interface):
        try:
            stats = psutil.net_io_counters(pernic=True).get(interface)
            if stats:
                return stats.bytes_sent + stats.bytes_recv
            return 0
        except:
            return 0

    def update_data(self):
        last_wifi_bytes = self.get_network_speed('Wi-Fi')
        last_ethernet_bytes = self.get_network_speed('Ethernet')
        
        while self.running:
            # Update waktu
            self.times.append(time.time())

            # CPU Usage
            self.cpu_data.append(psutil.cpu_percent())

            # RAM Usage
            self.ram_data.append(psutil.virtual_memory().percent)

            # Disk Usage
            self.disk_data.append(psutil.disk_usage('/').percent)

            # GPU Usage
            try:
                gpus = GPUtil.getGPUs()
                if gpus:
                    self.gpu_data.append(gpus[0].load * 100)
                else:
                    self.gpu_data.append(0)
            except:
                self.gpu_data.append(0)

            # Network speeds
            new_wifi_bytes = self.get_network_speed('Wi-Fi')
            new_ethernet_bytes = self.get_network_speed('Ethernet')
            
            # Konversi ke Mbps
            wifi_speed = (new_wifi_bytes - last_wifi_bytes) * 8 / 1_000_000
            ethernet_speed = (new_ethernet_bytes - last_ethernet_bytes) * 8 / 1_000_000
            
            self.wifi_data.append(wifi_speed)
            self.ethernet_data.append(ethernet_speed)
            
            last_wifi_bytes = new_wifi_bytes
            last_ethernet_bytes = new_ethernet_bytes

            # Update grafik
            self.update_plots()
            
            time.sleep(1)

    def update_plots(self):
        # Update setiap line plot
        x_data = list(range(len(self.cpu_data)))
        
        self.cpu_line.set_data(x_data, self.cpu_data)
        self.ram_line.set_data(x_data, self.ram_data)
        self.disk_line.set_data(x_data, self.disk_data)
        self.gpu_line.set_data(x_data, self.gpu_data)
        self.wifi_line.set_data(x_data, self.wifi_data)
        self.ethernet_line.set_data(x_data, self.ethernet_data)

        # Rescale axes jika diperlukan
        for ax in [self.ax1, self.ax2, self.ax3, self.ax4, self.ax5, self.ax6]:
            ax.relim()
            ax.autoscale_view()
            ax.set_xlim(0, self.data_points)

        # Refresh canvas
        self.canvas.draw()

    def on_closing(self):
        self.running = False
        self.monitor_thread.join()
        self.root.destroy()

if __name__ == "__main__":
    root = tk.Tk()
    app = SystemMonitor(root)
    root.protocol("WM_DELETE_WINDOW", app.on_closing)
    root.mainloop()