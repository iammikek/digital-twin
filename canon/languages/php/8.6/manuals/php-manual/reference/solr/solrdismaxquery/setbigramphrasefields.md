<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrdismaxquery/setbigramphrasefields.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrDisMaxQuery::setBigramPhraseFields

Sets Bigram Phrase Fields and their boosts (and slops) using pf2 parameter

# Description

    SolrDisMaxQuery SolrDisMaxQuery::setBigramPhraseFields(string $fields)

Sets Bigram Phrase Fields (pf2) and their boosts (and slops)

# Parameters

`fields`  
Fields boosts (slops)

# Return Values

`SolrDisMaxQuery`

# Examples

<div class="example">

<div class="title">

`SolrDisMaxQuery::setBigramPhraseFields` example

</div>

```
<?php
$dismaxQuery = new SolrDisMaxQuery("lucene");
$dismaxQuery->setBigramPhraseFields("cat~5.1^2 feature^4.5");
echo $dismaxQuery.PHP_EOL;

?>

   
```

    q=lucene&defType=edismax&pf2=cat~5.1^2 feature^4.5

       

</div>

# See Also

SolrDisMaxQuery::setBigramPhraseSlop

SolrDisMaxQuery::addBigramPhraseFields

SolrDisMaxQuery::removeBigramPhraseField

SolrDisMaxQuery::setTrigramPhraseFields
