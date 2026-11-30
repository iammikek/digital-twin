<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrdismaxquery/setminimummatch.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrDisMaxQuery::setMinimumMatch

Set Minimum "Should" Match (mm)

# Description

    SolrDisMaxQuery SolrDisMaxQuery::setMinimumMatch(string $value)

Set Minimum "Should" Match parameter (mm). If the default query operator is AND then mm=100%, if the default query operator (q.op) is OR, then mm=0%.

# Parameters

`value`  
Minimum match value/expression

# Return Values

`SolrDisMaxQuery`

# Examples

<div class="example">

<div class="title">

`SolrDisMaxQuery::setMinimumMatch` example

</div>

```
<?php

$dismaxQuery = new SolrDisMaxQuery("lucene");
// 75% of the query clauses must match
$dismaxQuery->setMinimumMatch("75%");
echo $dismaxQuery . PHP_EOL;

?>

   
```

    q=lucene&defType=edismax&mm=75%

       

</div>
