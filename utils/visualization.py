import matplotlib.pyplot as plt
import cv2
import numpy as np

def plot_rgb_histogram(rgb):
    fig, ax = plt.subplots(figsize=(10, 4.5))
    for idx, (name, color) in enumerate([("Red","#d9534f"),("Green","#4b9b65"),("Blue","#4779c4")]):
        hist = cv2.calcHist([rgb], [idx], None, [256], [0,256]).flatten()
        ax.plot(hist, color=color, label=name, linewidth=1.6)
    ax.set(title="Histogram kanal RGB", xlabel="Intensitas piksel (0–255)", ylabel="Jumlah piksel")
    ax.legend(); ax.grid(alpha=.2); fig.tight_layout()
    return fig

def plot_hsv_histogram(hsv):
    fig, axes = plt.subplots(3, 1, figsize=(10, 8))
    names = [("Hue (H)",0,180,"#8c65b5"),("Saturation (S)",1,256,"#d58b37"),("Value (V)",2,256,"#4d8a70")]
    for ax, (name, channel, upper, color) in zip(axes, names):
        hist = cv2.calcHist([hsv],[channel],None,[upper],[0,upper]).flatten()
        ax.plot(hist,color=color,linewidth=1.5)
        ax.set_title(name,loc="left",fontweight="bold")
        ax.set_xlim(0,upper-1); ax.set_ylabel("Piksel"); ax.grid(alpha=.2)
    axes[-1].set_xlabel("Nilai kanal (skala OpenCV)")
    fig.tight_layout()
    return fig

def plot_gray_histogram(gray):
    fig, ax = plt.subplots(figsize=(10,3.8))
    hist = cv2.calcHist([gray],[0],None,[256],[0,256]).flatten()
    ax.plot(hist,color="#566e61",linewidth=1.7)
    ax.fill_between(np.arange(256),hist,alpha=.15,color="#8eaa94")
    ax.set(title="Histogram grayscale",xlabel="Intensitas keabuan (0–255)",ylabel="Jumlah piksel")
    ax.grid(alpha=.2); fig.tight_layout()
    return fig

def plot_channel_comparison(rgb):
    fig, axes = plt.subplots(1,3,figsize=(12,3.5))
    for idx,(name,color) in enumerate([("Red","#d9534f"),("Green","#4b9b65"),("Blue","#4779c4")]):
        hist=cv2.calcHist([rgb],[idx],None,[256],[0,256]).flatten()
        axes[idx].plot(hist,color=color)
        axes[idx].set_title(name); axes[idx].set_xlim(0,255); axes[idx].grid(alpha=.2)
        axes[idx].set_xlabel("Intensitas")
    fig.suptitle("Perbandingan histogram setiap kanal RGB")
    fig.tight_layout()
    return fig

def plot_color_distribution(ratios):
    labels=["Hijau","Kuning","Oranye"]
    values=[ratios["green"]*100,ratios["yellow"]*100,ratios["orange"]*100]
    fig,ax=plt.subplots(figsize=(8,3.6))
    bars=ax.bar(labels,values,color=["#78a878","#efc84a","#ef9146"],width=.55)
    ax.set_ylabel("Proporsi piksel (%)"); ax.set_title("Proporsi kelompok warna terdeteksi")
    ax.set_ylim(0,max(10,max(values)*1.2))
    ax.grid(axis="y",alpha=.2)
    for bar,val in zip(bars,values):
        ax.text(bar.get_x()+bar.get_width()/2,bar.get_height()+.5,f"{val:.2f}%",ha="center",fontweight="bold")
    fig.tight_layout()
    return fig
