<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/manager/startsession.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MongoDB\Driver\Manager::startSession

Start a new client session for use with this client

# Description

    MongoDB\Driver\Session MongoDB\Driver\Manager::startSession([array $options = null])

Creates a `MongoDB\Driver\Session` for the given options. The session may then be specified when executing commands, queries, and write operations.

> [!NOTE]
> A `MongoDB\Driver\Session` can only be used with the `MongoDB\Driver\Manager` from which it was created.

# Parameters

`options`  
<table>
<caption>options</caption>
<thead>
<tr>
<th>Option</th>
<th>Type</th>
<th>Description</th>
<th>Default</th>
</tr>
</thead>
<tbody>
<tr>
<td>causalConsistency</td>
<td><code>bool</code></td>
<td><p>Configure causal consistency in a session. If <code>true</code>, each operation in the session will be causally ordered after the previous read or write operation. Set to <code>false</code> to disable causal consistency.</p>
<p>See <a href="https://www.mongodb.com/docs/manual/core/read-isolation-consistency-recency/#causal-consistency">Causal Consistency</a> in the MongoDB manual for more information.</p></td>
<td><code>true</code></td>
</tr>
<tr>
<td>defaultTransactionOptions</td>
<td><code>array</code></td>
<td><p>Default options to apply to newly created transactions. These options are used unless they are overridden when a transaction is started with different value for each option.</p>
<table>
<caption>options</caption>
<thead>
<tr>
<th>Option</th>
<th>Type</th>
<th>Description</th>
</tr>
</thead>
<tbody>
</tbody>
</table>
<p>This option is available in MongoDB 4.0+.</p></td>
<td><code>[]</code></td>
</tr>
<tr>
<td>snapshot</td>
<td><code>bool</code></td>
<td><p>Configure snapshot reads in a session. If <code>true</code>, a timestamp will be obtained from the first supported read operation in the session (i.e. <code>find</code>, <code>aggregate</code>, or unsharded <code>distinct</code>). Subsequent read operations within the session will then utilize a <code>"snapshot"</code> read concern level to read majority-committed data from that timestamp. Set to <code>false</code> to disable snapshot reads.</p>
<p>Snapshot reads require MongoDB 5.0+ and cannot be used with causal consistency, transactions, or write operations. If <code>"snapshot"</code> is <code>true</code>, <code>"causalConsistency"</code> will default to <code>false</code>.</p>
<p>See <a href="https://www.mongodb.com/docs/manual/reference/read-concern-snapshot/#read-concern-and-atclustertime">Read Concern "snapshot"</a> in the MongoDB manual for more information.</p></td>
<td><code>false</code></td>
</tr>
</tbody>
</table>

# Return Values

Returns a `MongoDB\Driver\Session`.

# Errors/Exceptions

Throws

MongoDB\Driver\Exception\InvalidArgumentException

if the

"causalConsistency"

and

"snapshot"

options are both

true

.

Throws

MongoDB\Driver\Exception\RuntimeException

if the session could not be created (e.g. libmongoc does not support crypto).

# Changelog

| Version | Description |
|----|----|
| PECL mongodb 1.11.0 | The `"snapshot"` option was added. |
| PECL mongodb 1.6.0 | The `"maxCommitTimeMS"` option was added to `"defaultTransactionOptions"`. |
| PECL mongodb 1.5.0 | The `"defaultTransactionOptions"` option was added. |

# See Also

MongoDB\Driver\Session

Causal Consistency

in the MongoDB manual
