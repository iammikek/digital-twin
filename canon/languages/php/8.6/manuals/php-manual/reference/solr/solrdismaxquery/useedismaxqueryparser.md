<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrdismaxquery/useedismaxqueryparser.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrDisMaxQuery::useEDisMaxQueryParser

Switch QueryParser to be EDisMax

# Description

    SolrDisMaxQuery SolrDisMaxQuery::useEDisMaxQueryParser()

Switch QueryParser to be EDisMax. By default the query builder uses edismax, if it was switched using SolrDisMaxQuery::useDisMaxQueryParser, it can be switched back using this method.

# Parameters

# Return Values

`SolrDisMaxQuery`

# Examples

<div class="example">

<div class="title">

`SolrDisMaxQuery::useEDisMaxQueryParser` example

</div>

```
<?php

$dismaxQuery = new SolrDisMaxQuery();
$dismaxQuery->useEDisMaxQueryParser();
echo $dismaxQuery;

?>

   
```

    defType=edismax

       

</div>
