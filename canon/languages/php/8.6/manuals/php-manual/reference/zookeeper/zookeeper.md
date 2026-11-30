<!-- Source: PHP Documentation, php/doc-en, reference/zookeeper/zookeeper.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Represents ZooKeeper session.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

Zookeeper

</div>

<div data-wrapper="1" role="class">

Zookeeper

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

<div role="class" data-wrapper="1" role="comment">

Constants

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

PERM_READ

</div>

<div data-wrapper="1" role="class">

1

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

PERM_WRITE

</div>

<div data-wrapper="1" role="class">

2

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

PERM_CREATE

</div>

<div data-wrapper="1" role="class">

4

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

PERM_DELETE

</div>

<div data-wrapper="1" role="class">

8

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

PERM_ADMIN

</div>

<div data-wrapper="1" role="class">

16

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

PERM_ALL

</div>

<div data-wrapper="1" role="class">

31

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EPHEMERAL

</div>

<div data-wrapper="1" role="class">

1

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

SEQUENCE

</div>

<div data-wrapper="1" role="class">

2

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

LOG_LEVEL_ERROR

</div>

<div data-wrapper="1" role="class">

1

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

LOG_LEVEL_WARN

</div>

<div data-wrapper="1" role="class">

2

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

LOG_LEVEL_INFO

</div>

<div data-wrapper="1" role="class">

3

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

LOG_LEVEL_DEBUG

</div>

<div data-wrapper="1" role="class">

4

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EXPIRED_SESSION_STATE

</div>

<div data-wrapper="1" role="class">

-112

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

AUTH_FAILED_STATE

</div>

<div data-wrapper="1" role="class">

-113

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

CONNECTING_STATE

</div>

<div data-wrapper="1" role="class">

1

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

ASSOCIATING_STATE

</div>

<div data-wrapper="1" role="class">

2

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

CONNECTED_STATE

</div>

<div data-wrapper="1" role="class">

3

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

READONLY_STATE

</div>

<div data-wrapper="1" role="class">

5

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

NOTCONNECTED_STATE

</div>

<div data-wrapper="1" role="class">

999

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

CREATED_EVENT

</div>

<div data-wrapper="1" role="class">

1

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

DELETED_EVENT

</div>

<div data-wrapper="1" role="class">

2

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

CHANGED_EVENT

</div>

<div data-wrapper="1" role="class">

3

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

CHILD_EVENT

</div>

<div data-wrapper="1" role="class">

4

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

SESSION_EVENT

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

NOTWATCHING_EVENT

</div>

<div data-wrapper="1" role="class">

-2

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

SYSTEMERROR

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

RUNTIMEINCONSISTENCY

</div>

<div data-wrapper="1" role="class">

-2

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

DATAINCONSISTENCY

</div>

<div data-wrapper="1" role="class">

-3

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

CONNECTIONLOSS

</div>

<div data-wrapper="1" role="class">

-4

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

MARSHALLINGERROR

</div>

<div data-wrapper="1" role="class">

-5

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

UNIMPLEMENTED

</div>

<div data-wrapper="1" role="class">

-6

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

OPERATIONTIMEOUT

</div>

<div data-wrapper="1" role="class">

-7

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

BADARGUMENTS

</div>

<div data-wrapper="1" role="class">

-8

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

INVALIDSTATE

</div>

<div data-wrapper="1" role="class">

-9

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

NEWCONFIGNOQUORUM

</div>

<div data-wrapper="1" role="class">

-13

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RECONFIGINPROGRESS

</div>

<div data-wrapper="1" role="class">

-14

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

OK

</div>

<div data-wrapper="1" role="class">

0

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

APIERROR

</div>

<div data-wrapper="1" role="class">

-100

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

NONODE

</div>

<div data-wrapper="1" role="class">

-101

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

NOAUTH

</div>

<div data-wrapper="1" role="class">

-102

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

BADVERSION

</div>

<div data-wrapper="1" role="class">

-103

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

NOCHILDRENFOREPHEMERALS

</div>

<div data-wrapper="1" role="class">

-108

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

NODEEXISTS

</div>

<div data-wrapper="1" role="class">

-110

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

NOTEMPTY

</div>

<div data-wrapper="1" role="class">

-111

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

SESSIONEXPIRED

</div>

<div data-wrapper="1" role="class">

-112

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

INVALIDCALLBACK

</div>

<div data-wrapper="1" role="class">

-113

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

INVALIDACL

</div>

<div data-wrapper="1" role="class">

-114

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

AUTHFAILED

</div>

<div data-wrapper="1" role="class">

-115

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

CLOSING

</div>

<div data-wrapper="1" role="class">

-116

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

NOTHING

</div>

<div data-wrapper="1" role="class">

-117

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

SESSIONMOVED

</div>

<div data-wrapper="1" role="class">

-118

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

NOTREADONLY

</div>

<div data-wrapper="1" role="class">

-119

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

EPHEMERALONLOCALSESSION

</div>

<div data-wrapper="1" role="class">

-120

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

NOWATCHER

</div>

<div data-wrapper="1" role="class">

-121

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

RECONFIGDISABLED

</div>

<div data-wrapper="1" role="class">

-122

</div>

# Predefined Constants

## ZooKeeper Permissions

<div data-wrapper="1" role="class">

`Zookeeper::PERM_READ`  
Can read nodes value and list its children

`Zookeeper::PERM_WRITE`  
Can set the nodes value

`Zookeeper::PERM_CREATE`  
Can create children

`Zookeeper::PERM_DELETE`  
Can delete children

`Zookeeper::PERM_ADMIN`  
Can execute set_acl()

`Zookeeper::PERM_ALL`  
All of the above flags ORd together

</div>

## ZooKeeper Create Flags

<div data-wrapper="1" role="class">

`Zookeeper::EPHEMERAL`  
If Zookeeper::EPHEMERAL flag is set, the node will automatically get removed if the client session goes away.

`Zookeeper::SEQUENCE`  
If the Zookeeper::SEQUENCE flag is set, a unique monotonically increasing sequence number is appended to the path name. The sequence number is always fixed length of 10 digits, 0 padded.

</div>

## ZooKeeper Log Levels

<div data-wrapper="1" role="class">

`Zookeeper::LOG_LEVEL_ERROR`  
Outputs only error messages

`Zookeeper::LOG_LEVEL_WARN`  
Outputs errors/warnings

`Zookeeper::LOG_LEVEL_INFO`  
Outputs big action messages besides errors/warnings

`Zookeeper::LOG_LEVEL_DEBUG`  
Outputs all

</div>

## ZooKeeper States

<div data-wrapper="1" role="class">

`Zookeeper::EXPIRED_SESSION_STATE`  
Connected but session expired

`Zookeeper::AUTH_FAILED_STATE`  
Connected but auth failed

`Zookeeper::CONNECTING_STATE`  
Connecting

`Zookeeper::ASSOCIATING_STATE`  
Associating

`Zookeeper::CONNECTED_STATE`  
Connected

`Zookeeper::READONLY_STATE`  
TODO: help us improve this extension.

`Zookeeper::NOTCONNECTED_STATE`  
Connection failed

</div>

## ZooKeeper Watch Types

<div data-wrapper="1" role="class">

`Zookeeper::CREATED_EVENT`  
A node has been created

This is only generated by watches on non-existent nodes. These watches are set using Zookeeper::exists.

`Zookeeper::DELETED_EVENT`  
A node has been deleted

This is only generated by watches on nodes. These watches are set using Zookeeper::exists and Zookeeper::get.

`Zookeeper::CHANGED_EVENT`  
A node has changed

This is only generated by watches on nodes. These watches are set using Zookeeper::exists and Zookeeper::get.

`Zookeeper::CHILD_EVENT`  
A change has occurred in the list of children

This is only generated by watches on the child list of a node. These watches are set using Zookeeper::getChildren.

`Zookeeper::SESSION_EVENT`  
A session has been lost

This is generated when a client loses contact or reconnects with a server.

`Zookeeper::NOTWATCHING_EVENT`  
A watch has been removed

This is generated when the server for some reason, probably a resource constraint, will no longer watch a node for a client.

</div>

## ZooKeeper System and Server-side Errors

<div data-wrapper="1" role="class">

`Zookeeper::SYSTEMERROR`  
This is never thrown by the server, it shouldn't be used other than to indicate a range. Specifically error codes greater than this value, but lesser than Zookeeper::APIERROR, are system errors.

`Zookeeper::RUNTIMEINCONSISTENCY`  
A runtime inconsistency was found.

`Zookeeper::DATAINCONSISTENCY`  
A data inconsistency was found.

`Zookeeper::CONNECTIONLOSS`  
Connection to the server has been lost.

`Zookeeper::MARSHALLINGERROR`  
Error while marshalling or unmarshalling data.

`Zookeeper::UNIMPLEMENTED`  
Operation is unimplemented.

`Zookeeper::OPERATIONTIMEOUT`  
Operation timeout.

`Zookeeper::BADARGUMENTS`  
Invalid arguments.

`Zookeeper::INVALIDSTATE`  
Invalid zhandle state.

`Zookeeper::NEWCONFIGNOQUORUM`  
No quorum of new config is connected and up-to-date with the leader of last committed config - try invoking reconfiguration after new servers are connected and synced.

Available as of ZooKeeper 3.5.0

`Zookeeper::RECONFIGINPROGRESS`  
Reconfiguration requested while another reconfiguration is currently in progress. This is currently not supported. Please retry.

Available as of ZooKeeper 3.5.0

</div>

## ZooKeeper API Errors

<div data-wrapper="1" role="class">

`Zookeeper::OK`  
Everything is OK.

`Zookeeper::APIERROR`  
This is never thrown by the server, it shouldn't be used other than to indicate a range. Specifically error codes greater than this value are API errors (while values less than this indicate a Zookeeper::SYSTEMERROR).

`Zookeeper::NONODE`  
Node does not exist.

`Zookeeper::NOAUTH`  
Not authenticated.

`Zookeeper::BADVERSION`  
Version conflict.

`Zookeeper::NOCHILDRENFOREPHEMERALS`  
Ephemeral nodes may not have children.

`Zookeeper::NODEEXISTS`  
The node already exists.

`Zookeeper::NOTEMPTY`  
The node has children.

`Zookeeper::SESSIONEXPIRED`  
The session has been expired by the server.

`Zookeeper::INVALIDCALLBACK`  
Invalid callback specified.

`Zookeeper::INVALIDACL`  
Invalid ACL specified.

`Zookeeper::AUTHFAILED`  
Client authentication failed.

`Zookeeper::CLOSING`  
ZooKeeper is closing.

`Zookeeper::NOTHING`  
(not error) No server responses to process.

`Zookeeper::SESSIONMOVED`  
Session moved to another server, so operation is ignored.

`Zookeeper::NOTREADONLY`  
State-changing request is passed to read-only server.

`Zookeeper::EPHEMERALONLOCALSESSION`  
Attempt to create ephemeral node on a local session.

`Zookeeper::NOWATCHER`  
The watcher couldn't be found.

`Zookeeper::RECONFIGDISABLED`  
Attempts to perform a reconfiguration operation when reconfiguration feature is disabled.

</div>
