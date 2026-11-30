<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrdismaxquery/usedismaxqueryparser.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SolrDisMaxQuery::useDisMaxQueryParser

Switch QueryParser to be DisMax Query Parser

# Description

    SolrDisMaxQuery SolrDisMaxQuery::useDisMaxQueryParser()

Switch QueryParser to be DisMax Query Parser

# Parameters

# Return Values

`SolrDisMaxQuery`

# Examples

<div class="example">

<div class="title">

`SolrDisMaxQuery::useDisMaxQueryParser` example

</div>

```
<?php

$dismaxQuery = new SolrDisMaxQuery();
$dismaxQuery->useDisMaxQueryParser();
echo $dismaxQuery;
?>

   
```

    defType=dismax

       

</div>

# See Also

SolrDisMaxQuery::useDisMaxQueryParser
