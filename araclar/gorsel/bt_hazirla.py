# Tomografi gerçek görüntü kaynaklarını hazırlar (bir kez çalıştırılır; çıktı kaynak_gorsel/bt/*.jpg depoda).
# Gerekli: pip install nibabel pynrrd pillow numpy. Ham veriler /tmp/dl altına indirilir:
#   3D Slicer örnek verileri (Slicer topluluğu: kısıtlamasız kullanım), github.com/Slicer/SlicerTestingData/releases/download/SHA256/<hash>
#     CT-brain.nrrd  6a5b6caccb76576a863beb095e3bfb910c50ca78f4c9bf043aa42f976cfa53d1  (CTBrain)
#     CT-chest.nrrd  4507b664690840abb6cb9af2d919377ffc4ef75b167cb6fd0f747befdb12e38e  (CTChest)
#   CTACardio (Slicer CTA-cardio.nrrd), NIfTI kopyası: raw.githubusercontent.com/neurolabusc/niivue-images/main/CT_Abdo.nii.gz
#   TotalSegmentator örnek BT (Apache-2.0): raw.githubusercontent.com/wasserth/TotalSegmentator/master/tests/reference_files/example_ct.nii.gz
import os, numpy as np, nrrd, nibabel as nib
from PIL import Image
DL = '/tmp/dl'
O = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kaynak_gorsel', 'bt')


def win(sl, c, w):
    lo = c - w / 2
    return (np.clip((sl - lo) / w, 0, 1) * 255).astype(np.uint8)


def nrrd_load(f):
    d, h = nrrd.read(os.path.join(DL, f)); D = np.array(h['space directions'])
    if D[0, 0] < 0: d = d[::-1]
    if D[1, 1] < 0: d = d[:, ::-1]
    return d


def ax(d, z):  # LPS -> ön yukarıda, hastanın sağı ekranın solunda
    return d[:, :, z].T


def nii(f):
    return nib.as_closest_canonical(nib.load(os.path.join(DL, f))).get_fdata()


def axr(a, z):  # RAS
    return np.rot90(a[:, :, z])[:, ::-1]


def save(im, name):
    im.save(os.path.join(O, name + '.jpg'), quality=86)


def main():
    os.makedirs(O, exist_ok=True)
    d = nrrd_load('CT-brain.nrrd'); box = (20, 10, 492, 482)
    for z, nm in ((33, 'beyin-bg'), (28, 'beyin-bazal')):
        save(Image.fromarray(win(ax(d, z), 40, 80)).crop(box).resize((500, 500), Image.LANCZOS), nm)
    for c, w, nm in ((40, 80, 'p-beyin'), (75, 215, 'p-subdural'), (600, 2800, 'p-kemik')):
        save(Image.fromarray(win(ax(d, 33), c, w)).crop(box).resize((240, 240), Image.LANCZOS), 'beyin-' + nm)
    c = nrrd_load('CT-chest.nrrd'); box = (40, 90, 472, 450)
    save(Image.fromarray(win(ax(c, 85), -600, 1500)).crop(box).resize((372, 310), Image.LANCZOS), 'toraks-akciger')
    save(Image.fromarray(win(ax(c, 85), 40, 400)).crop(box).resize((372, 310), Image.LANCZOS), 'toraks-mediasten')
    a = nii('CT_Abdo.nii.gz')
    for z, nm in ((150, 'toraks-k-pa2'), (60, 'abd-k-karaciger')):
        im = Image.fromarray(win(axr(a, z), 50, 400)); save(im.resize((im.width * 2, im.height * 2), Image.LANCZOS), nm)
    slab = a[114:130].max(axis=0); img = np.rot90(slab)[:, ::-1]
    im = Image.fromarray(win(img, 250, 800)); im = im.resize((im.width * 3, im.height * 3), Image.LANCZOS)
    save(im.crop((60, 330, 470, 768)), 'aort-sagittal-mip')
    t = nii('example_ct.nii.gz')
    im = Image.fromarray(win(axr(t, 92), 40, 400)); save(im.resize((im.width * 4, im.height * 4), Image.BICUBIC), 'abd-kontrastsiz-92')


if __name__ == '__main__':
    main()
