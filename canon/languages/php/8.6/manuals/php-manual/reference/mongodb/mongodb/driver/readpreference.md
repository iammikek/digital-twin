<!-- Source: PHP Documentation, php/doc-en, reference/mongodb/mongodb/driver/readpreference.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

# Class synopsis

<div data-wrapper="1" role="class">

MongoDB\Driver\ReadPreference

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\ReadPreference

</div>

<div data-wrapper="1" role="class">

MongoDB\BSON\Serializable

</div>

<div data-wrapper="1" role="class">

Serializable

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

mode

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

array

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

tags

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

maxStalenessSeconds

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

object

</div>

<div data-wrapper="1" role="class">

null

</div>

<div data-wrapper="1" role="class">

hedge

</div>

<div role="class" data-wrapper="1" role="comment">

Constants

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\ReadPreference::PRIMARY

</div>

<div data-wrapper="1" role="class">

primary

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\ReadPreference::PRIMARY_PREFERRED

</div>

<div data-wrapper="1" role="class">

primaryPreferred

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\ReadPreference::SECONDARY

</div>

<div data-wrapper="1" role="class">

secondary

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\ReadPreference::SECONDARY_PREFERRED

</div>

<div data-wrapper="1" role="class">

secondaryPreferred

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\ReadPreference::NEAREST

</div>

<div data-wrapper="1" role="class">

nearest

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\ReadPreference::NO_MAX_STALENESS

</div>

<div data-wrapper="1" role="class">

-1

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

MongoDB\Driver\ReadPreference::SMALLEST_MAX_STALENESS_SECONDS

</div>

<div data-wrapper="1" role="class">

90

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`mode`  
The read preference mode as a string (e.g. `"primary"`, `"secondary"`).

`tags`  
The tag set list used by the read preference, or `null` if no tag sets were specified.

`maxStalenessSeconds`  
The maximum staleness in seconds for reads, or `MongoDB\Driver\ReadPreference::NO_MAX_STALENESS` if no maximum staleness was specified.

`hedge`  
A document specifying the hedge options for the read preference, or `null` if no hedge options were specified.

> [!WARNING]
> This property is deprecated as hedged reads are deprecated in MongoDB 8.0.

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`MongoDB\Driver\ReadPreference::PRIMARY`  
All operations read from the current replica set primary. This is the default read preference for MongoDB.

`MongoDB\Driver\ReadPreference::PRIMARY_PREFERRED`  
In most situations, operations read from the primary but if it is unavailable, operations read from secondary members.

`MongoDB\Driver\ReadPreference::SECONDARY`  
All operations read from the secondary members of the replica set.

`MongoDB\Driver\ReadPreference::SECONDARY_PREFERRED`  
In most situations, operations read from secondary members but if no secondary members are available, operations read from the primary.

`MongoDB\Driver\ReadPreference::NEAREST`  
Operations read from member of the replica set with the least network latency, irrespective of the member's type.

`MongoDB\Driver\ReadPreference::NO_MAX_STALENESS`  
The default value for the `"maxStalenessSeconds"` option is to specify no limit on maximum staleness, which means that the driver will not consider a secondary's lag when choosing where to direct a read operation.

`MongoDB\Driver\ReadPreference::SMALLEST_MAX_STALENESS_SECONDS`  
The minimum value for the `"maxStalenessSeconds"` option is 90 seconds. The driver estimates secondaries' staleness by periodically checking the latest write date of each replica set member. Since these checks are infrequent, the staleness estimate is coarse. Thus, the driver cannot enforce a max staleness value of less than 90 seconds.

</div>

# Changelog

<table role="class">
<thead>
<tr>
<th>Version</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<tr>
<td>PECL mongodb 2.3.0</td>
<td>Added public readonly properties.</td>
</tr>
<tr>
<td>PECL mongodb 2.0.0</td>
<td><p>Removed the <code>MongoDB\Driver\ReadPreference::RP_PRIMARY</code>, <code>MongoDB\Driver\ReadPreference::RP_PRIMARY_PREFERRED</code>, <code>MongoDB\Driver\ReadPreference::RP_SECONDARY</code>, <code>MongoDB\Driver\ReadPreference::RP_SECONDARY_PREFERRED</code>, and <code>MongoDB\Driver\ReadPreference::RP_NEAREST</code> constants. The getMode method was also removed.</p></td>
</tr>
<tr>
<td>PECL mongodb 1.20.0</td>
<td><p>Deprecated the <code>MongoDB\Driver\ReadPreference::RP_PRIMARY</code>, <code>MongoDB\Driver\ReadPreference::RP_PRIMARY_PREFERRED</code>, <code>MongoDB\Driver\ReadPreference::RP_SECONDARY</code>, <code>MongoDB\Driver\ReadPreference::RP_SECONDARY_PREFERRED</code>, and <code>MongoDB\Driver\ReadPreference::RP_NEAREST</code> constants.</p></td>
</tr>
<tr>
<td>PECL mongodb 1.7.0</td>
<td><p>Added the <code>MongoDB\Driver\ReadPreference::PRIMARY</code>, <code>MongoDB\Driver\ReadPreference::PRIMARY_PREFERRED</code>, <code>MongoDB\Driver\ReadPreference::SECONDARY</code>, <code>MongoDB\Driver\ReadPreference::SECONDARY_PREFERRED</code>, and <code>MongoDB\Driver\ReadPreference::NEAREST</code> constants.</p>
<p>Implements Serializable.</p></td>
</tr>
<tr>
<td>PECL mongodb 1.2.0</td>
<td><p>Added the <code>MongoDB\Driver\ReadPreference::NO_MAX_STALENESS</code> and <code>MongoDB\Driver\ReadPreference::SMALLEST_MAX_STALENESS_SECONDS</code> constants.</p>
<p>Implements MongoDB\BSON\Serializable.</p></td>
</tr>
</tbody>
</table>
