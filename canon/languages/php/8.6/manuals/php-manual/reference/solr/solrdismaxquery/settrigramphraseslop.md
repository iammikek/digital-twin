<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrdismaxquery/settrigramphraseslop.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrDisMaxQuery::setTrigramPhraseSlop

Sets Trigram Phrase Slop (ps3 parameter)

# Description

    SolrDisMaxQuery SolrDisMaxQuery::setTrigramPhraseSlop(string $slop)

Sets Trigram Phrase Slop (ps3 parameter)

# Parameters

`slop`  
Phrase slop

# Return Values

`SolrDisMaxQuery`

# Examples

<div class="example">

<div class="title">

`SolrDisMaxQuery::setTrigramPhraseSlop` example

</div>

```
<?php

$dismaxQuery = new SolrDisMaxQuery('lucene');
$dismaxQuery->setTrigramPhraseSlop(2);
echo $dismaxQuery.PHP_EOL;

?>

   
```

    q=lucene&defType=edismax&ps3=2

       

</div>

# See Also

SolrDisMaxQuery::addTrigramPhraseField

SolrDisMaxQuery::removeTrigramPhraseField

SolrDisMaxQuery::setTrigramPhraseFields
