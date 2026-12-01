from utils import XMLTestCase


class DaPOSTestCase(XMLTestCase):
    edition = "da"

    def test_dansk_substantiv(self):
        # https://da.wiktionary.org/wiki/bog
        self.assertTransformEqual(
            """<!DOCTYPE html>
<html>
<head><title>bog</title></head>
<body>
<section><h2 id="Dansk">Dansk</h2>
<section><h3 id="Substantiv">Substantiv</h3>
<p id="mwEQ"><b about="#mwt5" typeof="mw:Transclusion" id="mwEg">bog</b> <i about="#mwt6" typeof="mw:Transclusion" id="mwEw">fælleskøn</i></p>
<ol><li>En <a rel="mw:WikiLink" href="./samling" title="samling">samling</a> <a rel="mw:WikiLink" href="./papir" title="papir">papirer</a> der er bundet sammen i ryggen.</li></ol>
<section><h4 id="Bøjning">Bøjning</h4>
<table border="0" about="#mwt8" typeof="mw:Transclusion">
<tbody><tr>
<td>Ental ubestemt<br/>en <b><a rel="mw:WikiLink" href="./bog" class="mw-selflink selflink">bog</a></b></td>
<td>Ental bestemt<br/><b><span lang="da"><a rel="mw:WikiLink" href="./bogen?action=edit&amp;redlink=1#Dansk" title="bogen" class="new">bogen</a></span></b></td>
<td>Flertal ubestemt<br/><b><span lang="da"><a rel="mw:WikiLink" href="./bøger?action=edit&amp;redlink=1#Dansk" title="bøger" class="new">bøger</a></span></b></td>
<td>Flertal bestemt<br/><b><span lang="da"><a rel="mw:WikiLink" href="./bøgerne?action=edit&amp;redlink=1#Dansk" title="bøgerne" class="new">bøgerne</a></span></b></td>
</tr></tbody></table>
</section>
</section>
<section><h3 id="Etymologi">Etymologi</h3>
<p>Fra oldnordisk.</p>
</section>
</section>
</body>
</html>""",
            [
                {
                    "def": """<section class="mw-parser-output" dir="ltr" lang="da">
<h4>Substantiv</h4>
<p><b>bog</b> <i>fælleskøn</i></p>
<ol><li>En <a title="samling" href="bword://samling">samling</a> <a title="papir" href="bword://papir">papirer</a> der er bundet sammen i ryggen.</li></ol>
<h4>Bøjning</h4>
<table border="0">
<tbody><tr>
<td>Ental ubestemt<br/>en <b><strong>bog</strong></b></td>
<td>Ental bestemt<br/><b><span lang="da">bogen</span></b></td>
<td>Flertal ubestemt<br/><b><span lang="da">bøger</span></b></td>
<td>Flertal bestemt<br/><b><span lang="da">bøgerne</span></b></td>
</tr></tbody></table>
</section>""",
                    "forms": ["bog", "bogen", "bøger", "bøgerne"],
                    "ids": ["Dansk", "Substantiv", "Bøjning"],
                }
            ],
        )

    def test_engelsk_substantiv(self):
        # https://da.wiktionary.org/wiki/book
        self.assertTransformEqual(
            """<!DOCTYPE html>
<html>
<head><title>book</title></head>
<body>
<section><h2 id="Engelsk">Engelsk</h2>
<section><h3 id="Substantiv">Substantiv</h3>
<p id="mwFQ"><b about="#mwt8" typeof="mw:Transclusion">book</b><span about="#mwt8"> (</span><i about="#mwt8">flertal</i><span about="#mwt8"> </span><b about="#mwt8"><span lang="en"><a rel="mw:WikiLink" href="./books?action=edit&amp;redlink=1#Engelsk" title="books" class="new">books</a></span></b><span about="#mwt8">)</span></p>
<ol><li><span lang="da" about="#mwt9" typeof="mw:Transclusion"><a rel="mw:WikiLink" href="./bog#Dansk" title="bog">bog</a></span></li></ol>
</section>
<section><h3 id="Kilder">Kilder</h3>
<ul><li>„<a rel="mw:ExtLink nofollow" href="https://dictionary.cambridge.org/dictionary/english/book" class="external text">book</a>“</li></ul>
</section>
</section>
</body>
</html>""",
            [
                {
                    "lang": "Engelsk",
                    "def": """<section class="mw-parser-output" dir="ltr" lang="da">
<h4>Substantiv</h4>
<p><b>book</b><span> (</span><i>flertal</i><span> </span><b><span lang="en">books</span></b><span>)</span></p>
<ol><li><span lang="da"><a title="bog" href="bword://bog#Dansk">bog</a></span></li></ol>
</section>""",
                    "forms": ["book", "books"],
                    "ids": ["Engelsk", "Substantiv"],
                    "links": ["bog#Dansk"],
                }
            ],
        )

    def test_synonymer(self):
        # https://da.wiktionary.org/wiki/dreng
        self.assertTransformEqual(
            """<!DOCTYPE html>
<html>
<head><title>dreng</title></head>
<body>
<section><h2>Dansk</h2>
<section><h3>Substantiv</h3>
<p><b>dreng</b></p>
<ol><li>hankønsbarn</li></ol>
<section><h4 id="Synonymer">Synonymer</h4>
<ul><li>(kælenavn): <a rel="mw:WikiLink" href="./gut" title="gut">gut</a></li></ul>
</section>
<section><h4 id="Antonymer">Antonymer</h4>
<ul><li><a rel="mw:WikiLink" href="./pige" title="pige">pige</a></li></ul>
</section>
<section><h4 id="Oversættelser"><span id="Overs.C3.A6ttelser" typeof="mw:FallbackId"></span>Oversættelser</h4>
<table border="0"><tbody><tr><td>* engelsk: boy</td></tr></tbody></table>
</section>
</section>
</section>
</body>
</html>""",
            [
                {
                    "def": """<section class="mw-parser-output" dir="ltr" lang="da">
<h4>Substantiv</h4>
<p><b>dreng</b></p>
<ol><li>hankønsbarn</li></ol>
<h4>Synonymer</h4>
<ul><li>(kælenavn): <a title="gut" href="bword://gut">gut</a></li></ul>
<h4>Antonymer</h4>
<ul><li><a title="pige" href="bword://pige">pige</a></li></ul>
</section>""",
                    "forms": ["dreng"],
                }
            ],
        )

    def test_ignored_language(self):
        self.assertTransformEqual(
            """<!DOCTYPE html>
<html>
<head><title>bok</title></head>
<body>
<section><h2>Norsk</h2>
<section><h3>Substantiv</h3>
<p><b>bok</b></p>
<ol><li>bok</li></ol>
</section>
</section>
</body>
</html>""",
            [],
        )
