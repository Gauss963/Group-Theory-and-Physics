# Group-Theory-and-Physics

S. Sternberg，Cambridge University Press 1994 年版。原稿共 443 頁，LaTeX 重排成 A4 共 411 頁。請從 [main.pdf](main.pdf) 閱讀，或開啟 [逐頁對照](compare.html) 與 [校對紀錄](PROOFREADING.md)。

## 編譯

在本目錄執行下列指令。測試版本為 Tectonic 0.17.0。初次編譯可能需要連線下載 TeX 巨集套件與字型。

~~~sh
tectonic main.tex
~~~

原始碼壓縮檔 group-theory-and-physics-latex.zip 可直接解壓編譯。編譯全書只需要 TeX 原始碼和 Tectonic。封面由 cover.tex 直接繪製，第二頁留白。正文為 chapter1.tex 至 chapter5.tex，附錄為 appendixA.tex 至 appendixG.tex。書前頁、序言、延伸閱讀與索引分別在 publication.tex、preface.tex、reading.tex、index.tex。插圖均由各章用 \input 載入 figures/ 下的 TikZ 原始碼。封面以 \include 載入。

## 單獨編譯及驗證

~~~sh
python tools/chapter.py 1
python tools/chapter.py A
python tools/verify.py
~~~

分章指令使用 Python 3，可將參數改成 front、1–5、A–G、reading 或 index，結果在 build/。分章版的頁碼從頭開始。目錄和索引跳轉請使用合併版。

驗證和產生對照圖片需要 PyMuPDF，可使用 conda 的 General 環境。驗證工具會依此版校對表檢查頁數、書籤、索引連結、圖檔、式號和表號。修改原始碼的行數或版面後，原校對表的行號或頁碼可能失效。

## 對照原稿

使用 compare.html 可按掃描頁序、章節、圖表及式號定位。左右鍵切換原稿，右欄可以獨立翻頁。公式跨章重號時可選擇掃描頁。例子包括 [圖 1.19](compare.html#56/56)、[式 (E.15)](compare.html#386/362) 和 [索引](compare.html#442/410)。

原始碼包省略兩份 PDF 及 854 張對照圖片。若在其他目錄還原對照工具，請將原稿 Group Theory and Physics.pdf 放在 main.tex 旁，編譯全書後執行下列指令，再開啟 compare.html。

~~~sh
python tools/render.py
~~~

proof/ 下的 TSV 是 UTF-8 定位表。scan 是原稿 PDF 的頁序，folio 是原書印刷頁碼，pdf 是合併版 PDF 頁序，皆從 1 起算。pages.tsv 逐頁列出原始碼起始行、對應頁面範圍及定位點。chapters.tsv、sections.tsv、equations.tsv、tables.tsv 和 figures.tsv 可分別按章、節、公式、表和插圖查找。
