<!-- Source: PHP Documentation, php/doc-en, reference/varnish/varnishlog.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

# Class synopsis

<div data-wrapper="1" role="class">

VarnishLog

</div>

<div data-wrapper="1" role="class">

VarnishLog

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

VarnishLog::TAG_Debug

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

VarnishLog::TAG_Error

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

VarnishLog::TAG_CLI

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

VarnishLog::TAG_StatSess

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

VarnishLog::TAG_ReqEnd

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

VarnishLog::TAG_SessionOpen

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

VarnishLog::TAG_SessionClose

</div>

<div data-wrapper="1" role="class">

6

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_BackendOpen

</div>

<div data-wrapper="1" role="class">

7

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_BackendXID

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

VarnishLog::TAG_BackendReuse

</div>

<div data-wrapper="1" role="class">

9

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_BackendClose

</div>

<div data-wrapper="1" role="class">

10

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_HttpGarbage

</div>

<div data-wrapper="1" role="class">

11

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_Backend

</div>

<div data-wrapper="1" role="class">

12

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_Length

</div>

<div data-wrapper="1" role="class">

13

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_FetchError

</div>

<div data-wrapper="1" role="class">

14

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_RxRequest

</div>

<div data-wrapper="1" role="class">

15

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_RxResponse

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

VarnishLog::TAG_RxStatus

</div>

<div data-wrapper="1" role="class">

17

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_RxURL

</div>

<div data-wrapper="1" role="class">

18

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_RxProtocol

</div>

<div data-wrapper="1" role="class">

19

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_RxHeader

</div>

<div data-wrapper="1" role="class">

20

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_TxRequest

</div>

<div data-wrapper="1" role="class">

21

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_TxResponse

</div>

<div data-wrapper="1" role="class">

22

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_TxStatus

</div>

<div data-wrapper="1" role="class">

23

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_TxURL

</div>

<div data-wrapper="1" role="class">

24

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_TxProtocol

</div>

<div data-wrapper="1" role="class">

25

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_TxHeader

</div>

<div data-wrapper="1" role="class">

26

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_ObjRequest

</div>

<div data-wrapper="1" role="class">

27

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_ObjResponse

</div>

<div data-wrapper="1" role="class">

28

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_ObjStatus

</div>

<div data-wrapper="1" role="class">

29

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_ObjURL

</div>

<div data-wrapper="1" role="class">

30

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_ObjProtocol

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

VarnishLog::TAG_ObjHeader

</div>

<div data-wrapper="1" role="class">

32

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_LostHeader

</div>

<div data-wrapper="1" role="class">

33

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_TTL

</div>

<div data-wrapper="1" role="class">

34

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_Fetch_Body

</div>

<div data-wrapper="1" role="class">

35

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_VCL_acl

</div>

<div data-wrapper="1" role="class">

36

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_VCL_call

</div>

<div data-wrapper="1" role="class">

37

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_VCL_trace

</div>

<div data-wrapper="1" role="class">

38

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_VCL_return

</div>

<div data-wrapper="1" role="class">

39

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_VCL_error

</div>

<div data-wrapper="1" role="class">

40

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_ReqStart

</div>

<div data-wrapper="1" role="class">

41

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_Hit

</div>

<div data-wrapper="1" role="class">

42

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_HitPass

</div>

<div data-wrapper="1" role="class">

43

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_ExpBan

</div>

<div data-wrapper="1" role="class">

44

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_ExpKill

</div>

<div data-wrapper="1" role="class">

45

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_WorkThread

</div>

<div data-wrapper="1" role="class">

46

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_ESI_xmlerror

</div>

<div data-wrapper="1" role="class">

47

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_Hash

</div>

<div data-wrapper="1" role="class">

48

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_Backend_health

</div>

<div data-wrapper="1" role="class">

49

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_VCL_Log

</div>

<div data-wrapper="1" role="class">

50

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

VarnishLog::TAG_Gzip

</div>

<div data-wrapper="1" role="class">

51

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`VarnishLog::TAG_Debug`  

`VarnishLog::TAG_Error`  

`VarnishLog::TAG_CLI`  

`VarnishLog::TAG_StatSess`  

`VarnishLog::TAG_ReqEnd`  

`VarnishLog::TAG_SessionOpen`  

`VarnishLog::TAG_SessionClose`  

`VarnishLog::TAG_BackendOpen`  

`VarnishLog::TAG_BackendXID`  

`VarnishLog::TAG_BackendReuse`  

`VarnishLog::TAG_BackendClose`  

`VarnishLog::TAG_HttpGarbage`  

`VarnishLog::TAG_Backend`  

`VarnishLog::TAG_Length`  

`VarnishLog::TAG_FetchError`  

`VarnishLog::TAG_RxRequest`  

`VarnishLog::TAG_RxResponse`  

`VarnishLog::TAG_RxStatus`  

`VarnishLog::TAG_RxURL`  

`VarnishLog::TAG_RxProtocol`  

`VarnishLog::TAG_RxHeader`  

`VarnishLog::TAG_TxRequest`  

`VarnishLog::TAG_TxResponse`  

`VarnishLog::TAG_TxStatus`  

`VarnishLog::TAG_TxURL`  

`VarnishLog::TAG_TxProtocol`  

`VarnishLog::TAG_TxHeader`  

`VarnishLog::TAG_ObjRequest`  

`VarnishLog::TAG_ObjResponse`  

`VarnishLog::TAG_ObjStatus`  

`VarnishLog::TAG_ObjURL`  

`VarnishLog::TAG_ObjProtocol`  

`VarnishLog::TAG_ObjHeader`  

`VarnishLog::TAG_LostHeader`  

`VarnishLog::TAG_TTL`  

`VarnishLog::TAG_Fetch_Body`  

`VarnishLog::TAG_VCL_acl`  

`VarnishLog::TAG_VCL_call`  

`VarnishLog::TAG_VCL_trace`  

`VarnishLog::TAG_VCL_return`  

`VarnishLog::TAG_VCL_error`  

`VarnishLog::TAG_ReqStart`  

`VarnishLog::TAG_Hit`  

`VarnishLog::TAG_HitPass`  

`VarnishLog::TAG_ExpBan`  

`VarnishLog::TAG_ExpKill`  

`VarnishLog::TAG_WorkThread`  

`VarnishLog::TAG_ESI_xmlerror`  

`VarnishLog::TAG_Hash`  

`VarnishLog::TAG_Backend_health`  

`VarnishLog::TAG_VCL_Log`  

`VarnishLog::TAG_Gzip`  

</div>
