<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrdismaxquery/setbigramphraseslop.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrDisMaxQuery::setBigramPhraseSlop

Sets Bigram Phrase Slop (ps2 parameter)

# Description

    SolrDisMaxQuery SolrDisMaxQuery::setBigramPhraseSlop(string $slop)

Sets Bigram Phrase Slop (ps2 parameter). A default slop for Bigram phrase fields.

# Parameters

`slop`  

# Return Values

`SolrDisMaxQuery`

# Examples

<div class="example">

<div class="title">

`SolrDisMaxQuery::setBigramPhraseSlop` example

</div>

```
<?php

$dismaxQuery = new SolrDisMaxQuery('lucene');

$dismaxQuery->setBigramPhraseSlop(5);
echo $dismaxQuery.PHP_EOL;

?>

   
```

    q=lucene&defType=edismax&ps2=5

       

</div>
