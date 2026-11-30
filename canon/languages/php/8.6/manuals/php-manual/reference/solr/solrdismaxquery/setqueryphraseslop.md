<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrdismaxquery/setqueryphraseslop.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrDisMaxQuery::setQueryPhraseSlop

Specifies the amount of slop permitted on phrase queries explicitly included in the user's query string (qf parameter)

# Description

    SolrDisMaxQuery SolrDisMaxQuery::setQueryPhraseSlop(string $slop)

The Query Phrase Slop is the amount of slop permitted on phrase queries explicitly included in the user's query string with the *qf* parameter.

slop refers to the number of positions one token needs to be moved in relation to another token in order to match a phrase specified in a query.

# Parameters

`slop`  
Amount of slop

# Return Values

`SolrDisMaxQuery`

# Examples

<div class="example">

<div class="title">

`SolrDisMaxQuery::setQueryPhraseSlop` example

</div>

```
<?php

$dismaxQuery = new SolrDisMaxQuery();
$dismaxQuery->setQueryPhraseSlop(3);
echo $dismaxQuery;
?>

   
```

    defType=edismax&qs=3

       

</div>
