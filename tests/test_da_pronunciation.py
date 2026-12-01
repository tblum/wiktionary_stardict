from utils import XMLTestCase


class DaPronunciationTestCase(XMLTestCase):
    edition = "da"

    def test_udtale_section(self):
        # IPA from the sibling "Udtale" section is added to the POS section,
        # audio file lists are removed
        self.assertTransformEqual(
            """<!DOCTYPE html>
<html>
<head><title>book</title></head>
<body>
<section><h2>Engelsk</h2>
<section><h3>Udtale</h3>
<ul><li><span>enPR: </span><span class="AHD enPR">bo͝ok</span>, <a rel="mw:WikiLink/Interwiki" href="https://da.wikipedia.org/wiki/Internationale%20fonetiske%20alfabet" class="extiw">IPA</a><span class="IPA" style="white-space: nowrap;"><span class="IPA" lang="">/bʊk/</span></span>
<ul><li><table class="audiotable"><tbody><tr><td class="audiofile"><span typeof="mw:File"><span title="noicon"><audio controls="" preload="none" resource="./Fil:En-uk-book.ogg"></audio></span></span></td></tr><tr><td class="audiometa">(<a rel="mw:WikiLink" href="./Fil:En-uk-book.ogg" title="Fil:En-uk-book.ogg">fil</a>)</td></tr></tbody></table></li></ul></li></ul>
</section>
<section><h3>Verbum</h3>
<p><b>book</b></p>
<ol><li>reservere</li></ol>
</section>
</section>
</body>
</html>""",
            [
                {
                    "def": """<section class="mw-parser-output" dir="ltr" lang="da">
<h4>Verbum</h4>
<ul><li><b>udtale: </b><span class="ipa">/bʊk/</span></li></ul>
<p><b>book</b></p>
<ol><li>reservere</li></ol>
</section>""",
                    "forms": ["book"],
                }
            ],
        )

    def test_udtale_inside_pos_section(self):
        self.assertTransformEqual(
            """<!DOCTYPE html>
<html>
<head><title>hus</title></head>
<body>
<section><h2>Dansk</h2>
<section><h3>Substantiv</h3>
<p><b>hus</b></p>
<ul><li><a rel="mw:WikiLink/Interwiki" href="https://da.wikipedia.org/wiki/IPA" class="extiw">IPA</a>: <span class="IPA"><span class="IPA" lang="">[ˈhuːˀs]</span></span></li>
<li>only audio file</li></ul>
<ol><li>bygning</li></ol>
</section>
</section>
</body>
</html>""",
            [
                {
                    "def": """<section class="mw-parser-output" dir="ltr" lang="da">
<h4>Substantiv</h4>
<p><b>hus</b></p>
<ul><li><b>udtale: </b><span class="ipa">[ˈhuːˀs]</span></li></ul>
<ol><li>bygning</li></ol>
</section>""",
                }
            ],
        )
