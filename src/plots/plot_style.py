# Written by Claude Opus 5.6 (claude-opus-5-6). User prompt: "I like really the colors of diagrams written in latex can
# we make plots same style or same colors even"
# Claude Opus 5.5 (claude-opus-5-5): red and MODEL_COLOR for "what the hell is the pink and red and all that" (colors by loss family).
# FAMILIES (legend by family, not by model) for "the plots are still bad inspire from this" (reference figures).
# Shared look of the report plots = the TikZ diagrams: light fill, dark outline, grey axes, LaTeX font.
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

EDGE = {"blue": "#000099", "orange": "#D96C00", "green": "#007300", "red": "#990000"}  # blue!60!black, orange!85!black, green!45!black, red!60!black
FILL = {"blue": "#E6E6FF", "orange": "#FFE3C7", "green": "#D1FFD1", "red": "#FFBFBF"}  # blue!10, orange!22, green!18, red!25
MODEL_COLOR = {  # one xcolor hue per loss family; lighter = smaller lambda / weaker variant
    "00_en_only": "#8C8CFF", "01_en_ar": "#000099",                                # BT: blue!45, blue!60!black
    "02_lam0.1": "#FFB973", "04_detach_en": "#FF8000", "03_lam0.5": "#B35900",     # matching: orange!55, orange, orange!70!black
    "05_length_balanced": "#00B300", "06_selective_correction": "#006600",         # green!70!black, green!40!black
    "skywork_v2_0.6b": "#8C8C8C", "skywork_v2_1.7b": "#000000",                    # black!45, black
}
FAMILIES = {  # legend entries (family name -> darkest member color, models); plots label single models directly
    "Bradley--Terry": ("#000099", ["00_en_only", "01_en_ar"]),
    "Margin matching": ("#B35900", ["02_lam0.1", "03_lam0.5", "04_detach_en"]),
    "Length bal. / selective corr.": ("#006600", ["05_length_balanced", "06_selective_correction"]),
    "Skywork-Reward-V2": ("#000000", ["skywork_v2_0.6b", "skywork_v2_1.7b"]),
}
DIVERGING =LinearSegmentedColormap.from_list("report", ["#FFB266", "white", "#8080FF"])  # orange!60, white, blue!50

plt.rcParams.update({
    "font.family": "cmr10", "mathtext.fontset": "cm", "axes.formatter.use_mathtext": True, "font.size": 11,
    "axes.edgecolor": "0.45", "xtick.color": "0.45", "ytick.color": "0.45", "xtick.labelcolor": "black", "ytick.labelcolor": "black",
    "axes.spines.top": False, "axes.spines.right": False, "axes.axisbelow": True, "grid.color": "0.9", "grid.linewidth": 0.7,
})