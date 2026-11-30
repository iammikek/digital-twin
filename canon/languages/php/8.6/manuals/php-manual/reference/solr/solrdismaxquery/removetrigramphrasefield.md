<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrdismaxquery/removetrigramphrasefield.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrDisMaxQuery::removeTrigramPhraseField

Removes a Trigram Phrase Field (pf3 parameter)

# Description

    SolrDisMaxQuery SolrDisMaxQuery::removeTrigramPhraseField(string $field)

Removes a Trigram Phrase Field (pf3 parameter)

# Parameters

`field`  
Field Name

# Return Values

`SolrDisMaxQuery`

# Examples

<div class="example">

<div class="title">

`SolrDisMaxQuery::removeTrigramPhraseField` example

</div>

```
<?php

$dismaxQuery = new SolrDisMaxQuery('lucene');
$dismaxQuery
->addTrigramPhraseField('cat', 2, 5.1)
->addTrigramPhraseField('feature', 4.5)
;
echo $dismaxQuery.PHP_EOL;
// reverse
$dismaxQuery
->removeTrigramPhraseField('cat');
echo $dismaxQuery.PHP_EOL;

?>

   
```

    q=lucene&defType=%s&pf3=cat~5.1^2 feature^4.5
    q=lucene&defType=%s&pf3=feature^4.5

       

</div>

# See Also

SolrDisMaxQuery::addTrigramPhraseField

SolrDisMaxQuery::setTrigramPhraseFields

SolrDisMaxQuery::setTrigramPhraseSlop
