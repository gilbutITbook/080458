Private Sub Button1_Click() 
    Dim userID As String
    Dim password As String
    Dim punchType As String

    ' 사용자 인증
    userID = InputBox("사용자 ID를 입력해주세요:")
    password = InputBox("패스워드를 입력해 주세요:")

    If Not Authenticate(userID, password) Then
        MsgBox "인증에 실패하였습니다."
        Exit Sub
    End If

    ' 타각 타입의 선택
    punchType = InputBox("타각 타입을 입력해 주세요: (출근, 퇴근, 휴식 시작, 휴식 끝)")

    ' 타각 처리
    PunchClock userID, punchType

    MsgBox punchType & "타각이 완료되었습니다."
End Sub


Function Authenticate(userID As String, password As String) As Boolean
    Dim ws As Worksheet
    Dim found As Range
     
    Set ws = ThisWorkbook.Sheets("Users")
    Set found = ws.Columns("A").Find(What:=userID, LookIn:=xlValues, LookAt:=xlWhole)
     
    If Not found Is Nothing Then
        If ws.Cells(found.Row, 2).Value = password Then
            MsgBox "어서 오세요," & userID & "씨"
            Authenticate = True
        Else
            MsgBox "패스워드가 틀립니다."
            Authenticate = False
        End If
    Else
        MsgBox "사용자 ID를 찾지 못하겠습니다."
        Authenticate = False
    End If
End Function


Sub PunchClock(userID As String, punchType As String)
    Dim ws As Worksheet
    Dim currentTime As String
    Dim lastRow As Long

    Set ws = ThisWorkbook.Sheets("Users")
    currentTime = Format(Now, "yyyy-mm-dd hh:mm:ss")

    ' 데이터의 기록
    lastRow = ws.Cells(ws.Rows.Count, "A").End(xlUp).Row + 1
    ws.Cells(lastRow, 1).Value = userID
    ws.Cells(lastRow, 3).Value = punchType
    ws.Cells(lastRow, 4).Value = currentTime
End Sub 
