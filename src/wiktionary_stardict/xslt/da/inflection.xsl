<?xml version="1.0" encoding="UTF-8"?>
<xsl:stylesheet
    version="3.0"
    xmlns:xsl="http://www.w3.org/1999/XSL/Transform"
    xmlns:xs="http://www.w3.org/2001/XMLSchema"
    xmlns:myfn="https://github.com/xxyzz"
    expand-text="yes"
    exclude-result-prefixes="#all">

  <!-- Inflected forms are bold text in old "da-noun", "da-verb"... template
       tables and plain links in new "da-noun-infl"... template tables
       inside the "Bøjning" subsection -->
  <xsl:function name="myfn:get-inflection-table-forms" as="xs:string*">
    <xsl:param name="pos-section" as="element(section)"/>
    <xsl:sequence
        select="distinct-values($pos-section/section
                [normalize-space(h4[1]) = 'Bøjning']//table//td/(a | b | span)
                ! myfn:get-element-forms(.))"/>
  </xsl:function>
</xsl:stylesheet>
