<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrdismaxquery/settiebreaker.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrDisMaxQuery::setTieBreaker

Sets Tie Breaker parameter (tie parameter)

# Description

    SolrDisMaxQuery SolrDisMaxQuery::setTieBreaker(string $tieBreaker)

Sets Tie Breaker parameter (tie parameter)

# Parameters

`tieBreaker`  
The *tie* parameter specifies a float value (which should be something much less than 1) to use as tiebreaker in DisMax queries.

# Return Values

`SolrDisMaxQuery`

# Examples

<div class="example">

<div class="title">

`SolrDisMaxQuery::setTieBreaker` example

</div>

```
<?php

$dismaxQuery = new SolrDisMaxQuery();
$dismaxQuery->setTieBreaker(0.1);

echo $dismaxQuery;

?>

   
```

    defType=edismax&tie=0.1

       

</div>
