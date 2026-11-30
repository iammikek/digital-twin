<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrdismaxquery/settrigramphrasefields.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrDisMaxQuery::setTrigramPhraseFields

Directly Sets Trigram Phrase Fields (pf3 parameter)

# Description

    SolrDisMaxQuery SolrDisMaxQuery::setTrigramPhraseFields(string $fields)

Directly Sets Trigram Phrase Fields (pf3 parameter)

# Parameters

`fields`  
Trigram Phrase Fields

# Return Values

`SolrDisMaxQuery`

# Examples

<div class="example">

<div class="title">

`SolrDisMaxQuery::setTrigramPhraseFields` example

</div>

```
<?php

$dismaxQuery = new SolrDisMaxQuery('lucene');
$dismaxQuery->setTrigramPhraseFields('cat~5.1^2 feature^4.5');
echo $dismaxQuery.PHP_EOL;

?>

   
```

    q=lucene&defType=edismax&pf3=cat~5.1^2 feature^4.5

       

</div>

# See Also

SolrDisMaxQuery::addTrigramPhraseField

SolrDisMaxQuery::removeTrigramPhraseField

SolrDisMaxQuery::setTrigramPhraseSlop
