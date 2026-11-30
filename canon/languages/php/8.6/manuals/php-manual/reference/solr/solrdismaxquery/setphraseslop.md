<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrdismaxquery/setphraseslop.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrDisMaxQuery::setPhraseSlop

Sets the default slop on phrase queries (ps parameter)

# Description

    SolrDisMaxQuery SolrDisMaxQuery::setPhraseSlop(string $slop)

Sets the default amount of slop on phrase queries built with "pf", "pf2" and/or "pf3" fields (affects boosting). "ps" parameter

# Parameters

`slop`  

# Return Values

`SolrDisMaxQuery`

# Examples

<div class="example">

<div class="title">

`SolrDisMaxQuery::setPhraseSlop` example

</div>

```
<?php

$dismaxQuery = new SolrDisMaxQuery('lucene');

$dismaxQuery->setPhraseSlop(4);
echo $dismaxQuery.PHP_EOL;

?>

   
```

    q=lucene&defType=edismax&ps=4

       

</div>
