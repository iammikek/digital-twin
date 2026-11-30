<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrdismaxquery/addbigramphrasefield.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrDisMaxQuery::addBigramPhraseField

Adds a Phrase Bigram Field (pf2 parameter)

# Description

    SolrDisMaxQuery SolrDisMaxQuery::addBigramPhraseField(string $field, string $boost, [string $slop])

Adds a Phrase Bigram Field (pf2 parameter) output format: field~slop^boost OR field^boost Slop is optional

# Parameters

`field`  

`boost`  

`slop`  

# Return Values

`SolrDisMaxQuery`

# Examples

<div class="example">

<div class="title">

`SolrDisMaxQuery::addBigramPhraseField` example

</div>

```
<?php

$dismaxQuery = new SolrDisMaxQuery("lucene");
$dismaxQuery
    ->addBigramPhraseField('cat', 2, 5.1)
    ->addBigramPhraseField('feature', 4.5)
;
echo $dismaxQuery;

?>

   
```

    q=lucene&defType=edismax&pf2=cat~5.1^2 feature^4.5

       

</div>

# See Also

SolrDisMaxQuery::removeBigramPhraseField

SolrDisMaxQuery::setBigramPhraseFields

SolrDisMaxQuery::setBigramPhraseSlop
