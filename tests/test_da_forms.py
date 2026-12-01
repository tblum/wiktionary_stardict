from utils import XMLTestCase


class DaFormsTestCase(XMLTestCase):
    edition = "da"

    def test_verb_table_forms(self):
        # https://da.wiktionary.org/wiki/spise
        self.assertTransformEqual(
            """<!DOCTYPE html>
<html>
<head><title>spise</title></head>
<body>
<section><h2>Dansk</h2>
<section><h3>Verbum</h3>
<p><b>spise</b></p>
<ol><li>indtage føde</li></ol>
<section><h4>Bøjning</h4>
<table><tbody><tr>
<td>Infinitiv<br/>at <b><a rel="mw:WikiLink" href="./spise" class="mw-selflink selflink">spise</a></b></td>
<td>Præsens<br/><b><span lang="da"><a rel="mw:WikiLink" href="./spiser#Dansk" title="spiser">spiser</a></span></b></td>
<td>Præteritum<br/><b>spiste</b></td>
</tr></tbody></table>
</section>
<section><h4>Oversættelser</h4>
<table><tbody><tr><td><b>ignored</b></td></tr></tbody></table>
</section>
</section>
</section>
</body>
</html>""",
            [
                {
                    "forms": ["spise", "spiser", "spiste"],
                }
            ],
        )

    def test_da_noun_infl_table(self):
        # https://da.wiktionary.org/wiki/dreng uses Template:da-noun-infl,
        # forms are plain links inside a collapsible div
        self.assertTransformEqual(
            """<!DOCTYPE html>
<html>
<head><title>dreng</title></head>
<body>
<section><h2>Dansk</h2>
<section><h3>Substantiv</h3>
<p><b>dreng</b> <i>fælleskøn</i></p>
<ol><li>hankønsbarn</li></ol>
<section><h4 id="Bøjning"><span id="B.C3.B8jning" typeof="mw:FallbackId"></span>Bøjning</h4>
<div class="NavHead" align="center">Bøjning af „dreng“</div><div class="NavContent">
<table class="inflection-table"><tbody>
<tr><th><i>ubestemt</i></th><th><i>bestemt</i></th><th><i>flertal</i></th></tr>
<tr><td><a rel="mw:WikiLink" href="./dreng" class="mw-selflink selflink">dreng</a></td>
<td><span class="form-of singular-definite-form-of lang-da"><a rel="mw:WikiLink" href="./drengen?action=edit&amp;redlink=1#Dansk" title="drengen" class="new">drengen</a></span></td>
<td><span class="form-of plural-indefinite-form-of lang-da"><a rel="mw:WikiLink" href="./drenge#Dansk" title="drenge">drenge</a></span></td></tr>
</tbody></table></div>
</section>
</section>
</section>
</body>
</html>""",
            [
                {
                    "forms": ["dreng", "drengen", "drenge"],
                }
            ],
        )

    def test_headword_forms(self):
        # forms in parentheses from "en-noun" like headword templates
        self.assertTransformEqual(
            """<!DOCTYPE html>
<html>
<head><title>boy</title></head>
<body>
<section><h2>Engelsk</h2>
<section><h3>Substantiv</h3>
<p><b>boy</b> (<i>flertal</i> <b><span lang="en"><a rel="mw:WikiLink" href="./boys#Engelsk" title="boys">boys</a></span></b>)</p>
<ol><li>dreng</li></ol>
</section>
</section>
</body>
</html>""",
            [
                {
                    "forms": ["boy", "boys"],
                }
            ],
        )
