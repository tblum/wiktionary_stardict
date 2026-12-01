<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet
    version="3.0"
    xmlns:xsl="http://www.w3.org/1999/XSL/Transform"
    xmlns:xs="http://www.w3.org/2001/XMLSchema"
    xmlns:myfn="https://github.com/xxyzz"
    expand-text="yes"
    exclude-result-prefixes="#all">

  <xsl:include href="../image.xsl"/>
  <xsl:include href="inflection.xsl"/>
  <xsl:include href="pronunciation.xsl"/>

  <xsl:template match="section" mode="pos">
    <xsl:param name="language"/>
    <!-- headword line created by Template:pn or "en-noun" like templates,
         bold links are inflected forms -->
    <xsl:variable
        name="headword-forms" select="p[b][1]/b ! normalize-space(.)" as="xs:string*"/>
    <xsl:variable
        name="table-forms" as="xs:string*"
        select="myfn:get-inflection-table-forms(.)"/>
    <xsl:variable
        name="unique-forms" as="xs:string*"
        select="distinct-values(($headword-forms, $title, $table-forms)[. != ''])"/>

    <xsl:variable name="definition">
      <section class="mw-parser-output" dir="ltr" lang="da">
        <xsl:apply-templates select="h3 | h4 | h5 | h6" mode="pos-heading"/>
        <!-- "Udtale" is usually a sibling section before the POS sections -->
        <xsl:apply-templates
            select="preceding-sibling::section[normalize-space(h3[1]) = 'Udtale']/ul"
            mode="pron"/>
        <xsl:apply-templates select="p | ul | ol | dl | section" mode="pos-li"/>
      </section>
    </xsl:variable>

    <xsl:variable name="images" as="xs:string*">
      <xsl:sequence select="$definition//img/@src"/>
    </xsl:variable>

    <xsl:variable name="final-definition">
      <xsl:apply-templates select="$definition" mode="convert-img"/>
    </xsl:variable>

    <xsl:sequence
        select="map{'lang': $language,
                'page_id': $page-id,
                'forms': array{$unique-forms},
                'def': serialize($final-definition),
                'images': array{$images},
                'form_of_targets': array{},
                'form_of_only': false(),
                'ids': array{myfn:get-pos-section-ids(.)},
                'svg': array{myfn:get-svg-data($final-definition)},
                'links': array{myfn:get-links($final-definition)}}"/>
  </xsl:template>

  <xsl:template match="h3 | h4 | h5 | h6" mode="pos-heading">
    <h4><xsl:apply-templates mode="clean-content"/></h4>
  </xsl:template>

  <xsl:template match="ol" mode="pos-li">
    <ol><xsl:apply-templates mode="pos-li"/></ol>
  </xsl:template>

  <xsl:template match="li" mode="pos-li">
    <li><xsl:apply-templates mode="pos-li"/></li>
  </xsl:template>

  <xsl:template match="ul" mode="pos-li">
    <xsl:apply-templates select="." mode="pron"/>
  </xsl:template>

  <!-- Keep the "Bøjning" subsection created by Template:-decl- and linkage
       subsections, ignore other subsections like "Oversættelser" -->
  <xsl:template match="section" mode="pos-li">
    <xsl:choose>
      <xsl:when test="normalize-space(h4[1]) = 'Bøjning'">
        <xsl:apply-templates select="h4" mode="pos-heading"/>
        <xsl:apply-templates select="table | div" mode="clean-content"/>
      </xsl:when>
      <xsl:when test="normalize-space(h4[1]) = ('Synonymer', 'Antonymer')">
        <xsl:apply-templates select="h4" mode="pos-heading"/>
        <xsl:apply-templates select="p | ul | dl" mode="clean-content"/>
      </xsl:when>
    </xsl:choose>
  </xsl:template>

  <xsl:template match="*" mode="pos-li">
    <xsl:apply-templates select="." mode="clean-content"/>
  </xsl:template>

  <!-- Remove heading anchor created for the pre-2003 MediaWiki encoding -->
  <xsl:template
      match="span[contains-token(@typeof, 'mw:FallbackId')]" mode="clean-content"/>

  <!-- Remove Template:wikipedia box -->
  <xsl:template
      match="div[contains-token(@class, 'sister-wikipedia')]" mode="clean-content"/>
</xsl:stylesheet>
