<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/query/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Query::\_\_construct

Create a new Query

# Description

    MongoDB\Driver\Query::__construct(array $filter, [array $queryOptions = null])

Constructs a new `MongoDB\Driver\Query`, which is an immutable value object that represents a database query. The query may then be executed with MongoDB\Driver\Manager::executeQuery.

# Parameters

`queryOptions`  
<table id="mongodb-driver-query.construct-queryOptions">
<caption>queryOptions</caption>
<thead>
<tr>
<th>Option</th>
<th>Type</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td>allowDiskUse</td>
<td><code>bool</code></td>
<td><p>Allows MongoDB to use temporary disk files to store data exceeding the 100 megabyte system memory limit while processing a blocking sort operation.</p></td>
</tr>
<tr>
<td>allowPartialResults</td>
<td><code>bool</code></td>
<td><p>For queries against a sharded collection, returns partial results from the mongos if some shards are unavailable instead of throwing an error.</p>
<p>Falls back to the deprecated <code>"partial"</code> option if not specified.</p></td>
</tr>
<tr>
<td>awaitData</td>
<td><code>bool</code></td>
<td>Use in conjunction with the <code>"tailable"</code> option to block a getMore operation on the cursor temporarily if at the end of data rather than returning no data. After a timeout period, the query returns as normal.</td>
</tr>
<tr>
<td>batchSize</td>
<td><code>int</code></td>
<td><p>The number of documents to return in the first batch. Defaults to 101. A batch size of 0 means that the cursor will be established, but no documents will be returned in the first batch.</p>
<p>In versions of MongoDB before 3.2, where queries use the legacy wire protocol OP_QUERY, a batch size of 1 will close the cursor irrespective of the number of matched documents.</p></td>
</tr>
<tr>
<td>comment</td>
<td><code>mixed</code></td>
<td><p>An arbitrary comment to help trace the operation through the database profiler, currentOp output, and logs.</p>
<p>The comment can be any valid BSON type for MongoDB 4.4+. Earlier server versions only support string values.</p>
<p>Falls back to the deprecated <code>"$comment"</code> modifier if not specified.</p></td>
</tr>
<tr>
<td>exhaust</td>
<td><code>bool</code></td>
<td><p>Stream the data down full blast in multiple "more" packages, on the assumption that the client will fully read all data queried. Faster when you are pulling a lot of data and know you want to pull it all down. Note: the client is not allowed to not read all the data unless it closes the connection.</p>
<p>This option is not supported by the find command in MongoDB 3.2+ and will force the driver to use the legacy wire protocol version (i.e. OP_QUERY).</p></td>
</tr>
<tr>
<td>explain</td>
<td><code>bool</code></td>
<td><p>If <code>true</code>, the returned <code>MongoDB\Driver\Cursor</code> will contain a single document that describes the process and indexes used to return the query.</p>
<p>Falls back to the deprecated <code>"$explain"</code> modifier if not specified.</p>
<p>This option is not supported by the find command in MongoDB 3.2+ and will only be respected when using the legacy wire protocol version (i.e. OP_QUERY). The <a href="https://www.mongodb.com/docs/manual/reference/command/explain/">explain</a> command should be used on MongoDB 3.0+.</p></td>
</tr>
<tr>
<td>hint</td>
<td><code>stringarrayobject</code></td>
<td><p>Index specification. Specify either the index name as a string or the index key pattern. If specified, then the query system will only consider plans using the hinted index.</p>
<p>Falls back to the deprecated <code>"hint"</code> option if not specified.</p></td>
</tr>
<tr>
<td>limit</td>
<td><code>int</code></td>
<td><p>The maximum number of documents to return. If unspecified, then defaults to no limit. A limit of 0 is equivalent to setting no limit.</p></td>
</tr>
<tr>
<td>max</td>
<td><code>arrayobject</code></td>
<td><p>The <em>exclusive</em> upper bound for a specific index.</p>
<p>Falls back to the deprecated <code>"$max"</code> modifier if not specified.</p></td>
</tr>
<tr>
<td>maxAwaitTimeMS</td>
<td><code>int</code></td>
<td><p>Positive integer denoting the time limit in milliseconds for the server to block a getMore operation if no data is available. This option should only be used in conjunction with the <code>"tailable"</code> and <code>"awaitData"</code> options.</p></td>
</tr>
<tr>
<td>maxTimeMS</td>
<td><code>int</code></td>
<td><p>The cumulative time limit in milliseconds for processing operations on the cursor. MongoDB aborts the operation at the earliest following interrupt point.</p>
<p>Falls back to the deprecated <code>"$maxTimeMS"</code> modifier if not specified.</p></td>
</tr>
<tr>
<td>min</td>
<td><code>arrayobject</code></td>
<td><p>The <em>inclusive</em> lower bound for a specific index.</p>
<p>Falls back to the deprecated <code>"$min"</code> modifier if not specified.</p></td>
</tr>
<tr>
<td>noCursorTimeout</td>
<td><code>bool</code></td>
<td>Prevents the server from timing out idle cursors after an inactivity period (10 minutes).</td>
</tr>
<tr>
<td>projection</td>
<td><code>arrayobject</code></td>
<td><p>The <a href="https://www.mongodb.com/docs/manual/tutorial/project-fields-from-query-results/">projection specification</a> to determine which fields to include in the returned documents.</p>
<p>If you are using the <a href="#mongodb.persistence.deserialization">ODM functionality</a> to deserialise documents as their original PHP class, make sure that you include the __pclass field in the projection. This is required for the deserialization to work and without it, the extension will return (by default) a <code>stdClass</code> object instead.</p></td>
</tr>
<tr>
<td>readConcern</td>
<td><code>MongoDB\Driver\ReadConcern</code></td>
<td><p>A read concern to apply to the operation. By default, the read concern from the <a href="#mongodb-driver-manager.construct-uri">MongoDB Connection URI</a> will be used.</p>
<p>This option is available in MongoDB 3.2+ and will result in an exception at execution time if specified for an older server version.</p></td>
</tr>
<tr>
<td>returnKey</td>
<td><code>bool</code></td>
<td><p>If <code>true</code>, returns only the index keys in the resulting documents. Default value is <code>false</code>. If <code>true</code> and the find command does not use an index, the returned documents will be empty.</p>
<p>Falls back to the deprecated <code>"$returnKey"</code> modifier if not specified.</p></td>
</tr>
<tr>
<td>showRecordId</td>
<td><code>bool</code></td>
<td><p>Determines whether to return the record identifier for each document. If <code>true</code>, adds a top-level <code>"$recordId"</code> field to the returned documents.</p>
<p>Falls back to the deprecated <code>"$showDiskLoc"</code> modifier if not specified.</p></td>
</tr>
<tr>
<td>singleBatch</td>
<td><code>bool</code></td>
<td>Determines whether to close the cursor after the first batch. Defaults to <code>false</code>.</td>
</tr>
<tr>
<td>skip</td>
<td><code>int</code></td>
<td>Number of documents to skip. Defaults to 0.</td>
</tr>
<tr>
<td>sort</td>
<td><code>arrayobject</code></td>
<td><p>The sort specification for the ordering of the results.</p>
<p>Falls back to the deprecated <code>"$orderby"</code> modifier if not specified.</p></td>
</tr>
<tr>
<td>tailable</td>
<td><code>bool</code></td>
<td>Returns a tailable cursor for a capped collection.</td>
</tr>
</tbody>
</table>

# Errors/Exceptions

# Changelog

<table>
<thead>
<tr>
<th>Version</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td>PECL mongodb 2.0.0</td>
<td><p>The <code>"partial"</code> option was removed. Use the <code>"allowPartialResults"</code> option instead.</p>
<p>The <code>"maxScan"</code> option was removed. Support for this option was removed in MongoDB 4.2.</p>
<p>The <code>"modifiers"</code> option was removed. This option was used for legacy query modifiers, which are all deprecated.</p>
<p>The <code>"oplogReplay"</code> option was removed. It is ignored in MongoDB 4.4 and newer.</p>
<p>The <code>"snapshot"</code> option was removed. Support for this option was removed in MongoDB 4.0.</p>
<p>A negative value for the <code>"limit"</code> option no longer implies <code>true</code> for the <code>"singleBatch"</code> option. To only receive a single batch of results, combine a positive <code>"limit"</code> value with the <code>"singleBatch"</code> option.</p></td>
</tr>
<tr>
<td>PECL mongodb 1.14.0</td>
<td><p>Added the <code>"let"</code> option. The <code>"comment"</code> option now accepts any type.</p></td>
</tr>
<tr>
<td>PECL mongodb 1.8.0</td>
<td><p>Added the <code>"allowDiskUse"</code> option.</p>
<p>The <code>"oplogReplay"</code> option is deprecated.</p></td>
</tr>
<tr>
<td>PECL mongodb 1.5.0</td>
<td><p>The <code>"maxScan"</code> and <code>"snapshot"</code> options are deprecated.</p></td>
</tr>
<tr>
<td>PECL mongodb 1.3.0</td>
<td><p>Added the <code>"maxAwaitTimeMS"</code> option.</p></td>
</tr>
<tr>
<td>PECL mongodb 1.2.0</td>
<td><p>Added the <code>"allowPartialResults"</code>, <code>"collation"</code>, <code>"comment"</code>, <code>"hint"</code>, <code>"max"</code>, <code>"maxScan"</code>, <code>"maxTimeMS"</code>, <code>"min"</code>, <code>"returnKey"</code>, <code>"showRecordId"</code>, and <code>"snapshot"</code> options.</p>
<p>Renamed the <code>"partial"</code> option to <code>"allowPartialResults"</code>. For backwards compatibility, <code>"partial"</code> will still be read if <code>"allowPartialResults"</code> is not specified.</p>
<p>Removed the legacy <code>"secondaryOk"</code> option, which is obsolete. For queries using the legacy wire protocol OP_QUERY, the driver will set the <code>secondaryOk</code> bit as needed in accordance with the <a href="https://github.com/mongodb/specifications/blob/master/source/server-selection/server-selection.md">Server Selection Specification</a>.</p></td>
</tr>
<tr>
<td>PECL mongodb 1.1.0</td>
<td>Added the <code>"readConcern"</code> option.</td>
</tr>
</tbody>
</table>

# Examples

<div class="example">

<div class="title">

`MongoDB\Driver\Query::__construct` example

</div>

```
<?php
/* Select only documents authord by "bjori" with at least 100 views */
$filter = [
    'author' => 'bjori',
    'views' => [
        '$gte' => 100,
    ],
];

$options = [
    /* Only return the following fields in the matching documents */
    'projection' => [
        'title' => 1,
        'article' => 1,
    ],
    /* Return the documents in descending order of views */
    'sort' => [
        'views' => -1
    ],
];

$query = new MongoDB\Driver\Query($filter, $options);

$manager = new MongoDB\Driver\Manager('mongodb://localhost:27017');
$readPreference = new MongoDB\Driver\ReadPreference(MongoDB\Driver\ReadPreference::PRIMARY);
$cursor = $manager->executeQuery('databaseName.collectionName', $query, ['readPreference' => $readPreference]);

foreach($cursor as $document) {
    var_dump($document);
}

?>

   
```

</div>

# See Also

MongoDB\Driver\Manager::executeQuery

MongoDB\Driver\Cursor
