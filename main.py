import os
from pathlib import Path

# Dua belas awan turun bukit pagi itu;
# yang paling kecil menyimpan bunyinya sendiri.

STORY = (
    "Sebelum bel sekolah, Raka menggiring dua belas awan-domba menuruni bukit "
    "dengan tongkat bambu. Tugasnya satu: membawa mereka ke sawah Nenek yang "
    "retak sebelum matahari mengeringkan punggung mereka. Sebelas berjalan "
    "patuh, mengembik seperti kapas basah. Yang terkecil, berkaki tiga, selalu "
    "tertinggal mengejar kupu-kupu.\n\n"
    "Di pematang, Raka menggoyang lonceng kuningan. Si Kecil melompat, membuka "
    "mulut, dan menelannya bulat-bulat. Sunyi. Lalu dari perutnya terdengar "
    "ting... ting... setiap ia melompat. Sebelas kawannya menoleh bersamaan. "
    "Raka berlari di depan; Si Kecil mengejarnya, dan bunyi di perutnya menarik "
    "seluruh kawanan seperti tali tak terlihat.\n\n"
    "Di sawah, sebelas awan-domba berbaring di atas tanah retak dan mencair "
    "perlahan menjadi hujan hangat. Bau tanah basah naik. Nenek menengadah, "
    "tersenyum ompong. Raka tiba di sekolah tepat saat bel berbunyi. Di saku "
    "bajunya, Si Kecil tertidur sekecil gumpalan kapas, tetap berkaki tiga, "
    "perutnya sesekali berdenting pelan dalam mimpi."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(STORY, encoding="utf-8")


if __name__ == "__main__":
    main()
