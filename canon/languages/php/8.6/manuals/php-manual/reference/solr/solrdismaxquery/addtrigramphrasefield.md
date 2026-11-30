<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrdismaxquery/addtrigramphrasefield.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrDisMaxQuery::addTrigramPhraseField

Adds a Trigram Phrase Field (pf3 parameter)

# Description

    SolrDisMaxQuery SolrDisMaxQuery::addTrigramPhraseField(string $field, string $boost, [string $slop])

Adds a Trigram Phrase Field (pf3 parameter)

# Parameters

`field`  
Field Name

`boost`  
Field Boost

`slop`  
Field Slop

# Return Values

`SolrDisMaxQuery`

# Examples

<div class="example">

<div class="title">

`SolrDisMaxQuery::addTrigramPhraseField` example

</div>

```
<?php

$dismaxQuery = new SolrDisMaxQuery('lucene');
$dismaxQuery
->addTrigramPhraseField('cat', 2, 5.1)
->addTrigramPhraseField('feature', 4.5)
;
echo $dismaxQuery.PHP_EOL;

?>

   
```

    q=lucene&defType=%s&pf3=cat~5.1^2 feature^4.5

       

</div>

# See Also

SolrDisMaxQuery::removeTrigramPhraseField

SolrDisMaxQuery::setTrigramPhraseFields

SolrDisMaxQuery::setTrigramPhraseSlop
