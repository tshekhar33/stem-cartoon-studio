"""Cut the pinching hand (hand, forearm, sleeve) out of the owner's template, without the presenter's face or torso.

    python3 hand_matte.py TEMPLATE.png OUT_RGBA.png
"""
import sys
import cv2
import numpy as np

src, out = sys.argv[1], sys.argv[2]
im = cv2.imread(src)
h, w = im.shape[:2]
# Region of interest: the left 700 px (hand) of the template.
mask = np.full((h, w), cv2.GC_BGD, np.uint8)
# probable foreground: generous polygon around fingers, palm, wrist and sleeve (template pixel coords)
pr_fg = np.array([[0, 560], [150, 520], [260, 560], [330, 600], [480, 610], [520, 640], [500, 690], [390, 720],
                  [330, 740], [300, 770], [430, 770], [520, 800], [525, 850], [470, 875], [330, 880], [300, 920],
                  [300, 1000], [320, 1060], [300, 1130], [330, 1300], [330, 1462], [0, 1462]], np.int32)
cv2.fillPoly(mask, [pr_fg], cv2.GC_PR_FGD)
# sure foreground: core of the fingers/palm/sleeve
core = np.array([[0, 640], [120, 610], [250, 640], [300, 700], [200, 800], [120, 900], [200, 1000], [180, 1100],
                 [120, 1300], [0, 1400]], np.int32)
cv2.fillPoly(mask, [core], cv2.GC_FGD)
for poly in ([[340, 620], [470, 625], [440, 665], [350, 680]], [[330, 790], [480, 805], [480, 845], [340, 860]]):
    cv2.fillPoly(mask, [np.array(poly, np.int32)], cv2.GC_FGD)
bgd, fgd = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
roi = (0, 450, 720, h - 450)
cv2.grabCut(im, mask, None, bgd, fgd, 6, cv2.GC_INIT_WITH_MASK)
alpha = np.where((mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
# keep the largest component, smooth the edge a touch
n, lab, stats, _ = cv2.connectedComponentsWithStats(alpha)
big = 1 + np.argmax(stats[1:, cv2.CC_STAT_AREA])
alpha = np.where(lab == big, 255, 0).astype(np.uint8)
# colour key: anything clearly blue is studio background, not skin or sleeve
b, g, r = [im[..., i].astype(int) for i in range(3)]
alpha[(b - r > 28) & (b > g - 10)] = 0
n, lab, stats, _ = cv2.connectedComponentsWithStats(alpha)
big = 1 + np.argmax(stats[1:, cv2.CC_STAT_AREA])
alpha = np.where(lab == big, 255, 0).astype(np.uint8)
alpha = cv2.morphologyEx(alpha, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
alpha = cv2.GaussianBlur(alpha, (0, 0), 1.6)
rgba = cv2.cvtColor(im, cv2.COLOR_BGR2BGRA)
# despill: pull blue fringes on the soft edge back to neutral
edge = (alpha > 0) & (alpha < 250)
bb = rgba[..., 0].astype(int); rr = rgba[..., 2].astype(int)
rgba[..., 0] = np.where(edge & (bb > rr), rr, bb).astype(np.uint8)
rgba[..., 3] = alpha
cv2.imwrite(out, rgba[:, :760])
