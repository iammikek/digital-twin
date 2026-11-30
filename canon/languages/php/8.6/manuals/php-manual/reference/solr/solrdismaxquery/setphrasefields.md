<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrdismaxquery/setphrasefields.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrDisMaxQuery::setPhraseFields

Sets Phrase Fields and their boosts (and slops) using pf2 parameter

# Description

    SolrDisMaxQuery SolrDisMaxQuery::setPhraseFields(string $fields)

Sets Phrase Fields (pf) and their boosts (and slops)

# Parameters

`fields`  
Fields, boosts \[, slops\]

# Return Values

`SolrDisMaxQuery`

# Examples

<div class="example">

<div class="title">

`SolrDisMaxQuery::setPhraseFields` example

</div>

```
<?php
$dismaxQuery = new SolrDisMaxQuery("lucene");
$dismaxQuery->setPhraseFields("cat~5.1^2 feature^4.5");
echo $dismaxQuery.PHP_EOL;

?>

   
```

    q=lucene&defType=edismax&pf=cat~5.1^2 feature^4.5

       

</div>

# See Also

SolrDisMaxQuery::addPhraseFields

SolrDisMaxQuery::removePhraseField
