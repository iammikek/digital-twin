<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrdismaxquery/removebigramphrasefield.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrDisMaxQuery::removeBigramPhraseField

Removes phrase bigram field (pf2 parameter)

# Description

    SolrDisMaxQuery SolrDisMaxQuery::removeBigramPhraseField(string $field)

Removes a Bigram Phrase Field (pf2 parameter) that was previously added using SolrDisMaxQuery::addBigramPhraseField

# Parameters

`field`  
The Field Name

# Return Values

`SolrDisMaxQuery`

# Examples

<div class="example">

<div class="title">

`SolrDisMaxQuery::removeBigramPhraseField` example

</div>

```
<?php

$dismaxQuery = new SolrDisMaxQuery("lucene");
$dismaxQuery
    ->addBigramPhraseField('cat', 2, 5.1)
    ->addBigramPhraseField('feature', 4.5)
;
echo $dismaxQuery.PHP_EOL;

// remove cat from pf2
$dismaxQuery
    ->removeBigramPhraseField('cat');
echo $dismaxQuery.PHP_EOL;

?>

   
```

    q=lucene&defType=edismax&pf2=cat~5.1^2 feature^4.5
    q=lucene&defType=edismax&pf2=feature^4.5

       

</div>

# See Also

SolrDisMaxQuery::addBigramPhraseField

SolrDisMaxQuery::setBigramPhraseFields

SolrDisMaxQuery::setBigramPhraseSlop
