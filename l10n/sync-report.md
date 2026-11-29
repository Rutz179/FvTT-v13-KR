# sync 리포트

Foundry 14.370 `en.json`에 맞춤 (2026-11-28, 손으로 sync — 이전 기준은 14.368 무렵).

추가 67 · 영어가 바뀜 12 · 삭제 5 · 미번역 0

## 새 키 (번역 넣음)

| 키 | 영어 | 번역 |
|---|---|---|
| `AMBIENT_LIGHT.FIELDS.hidden.label` | Hidden | 숨김 |
| `AMBIENT_LIGHT.FIELDS.hidden.hint` | Temporarily disable this light source. | 이 광원을 잠시 끕니다. |
| `APPLICATION.DIALOG.InputQueryWarning` | Anything you enter here will be shared with User "<strong>{user}</strong>". Please be mindful of sharing sensitive information. | 여기에 입력한 내용은 사용자 "<strong>{user}</strong>"에게 공유됩니다. 민감한 정보를 공유하지 않도록 주의하세요. |
| `COMPENDIUM.CreatePermissionDenied` | You do not have permission to create a Compendium pack. | 컴펜디엄 팩을 만들 권한이 없습니다. |
| `CONTROLS.RegionGrid` | Draw Grid Spaces | 격자 칸 그리기 |
| `CONTROLS.RegionGridP` | <span class="reference">Click</span> to add grid spaces. <span class="reference">Right-Click</span> to remove the last grid space. <span class="reference">Double Click</span> to finish. | <span class="reference">클릭</span>해서 격자 칸을 추가합니다. <span class="reference">오른쪽 클릭</span>으로 마지막 격자 칸을 지웁니다. <span class="reference">더블 클릭</span>으로 끝냅니다. |
| `DOCUMENT.FIELDS.locked.label` | Locked | 잠금 |
| `DOCUMENT.FIELDS.locked.hint` | Prevent canvas manipulation and edits via the palette. | 캔버스 조작과 팔레트를 통한 편집을 막습니다. |
| `DRAWING.FIELDS.hidden.label` | Hidden | 숨김 |
| `DRAWING.FIELDS.hidden.hint` | Hide this Drawing from every player except its author. | 이 그림을 만든 사람을 뺀 모든 플레이어에게서 숨깁니다. |
| `ERROR.TooManyAdminAttempts` | Too many failed server administrator login attempts. Please try again in a few minutes. | 서버 관리자 로그인 실패가 너무 많습니다. 몇 분 뒤에 다시 시도하세요. |
| `GAME.WorldShuttingDown` | The game world is shutting down and you will be returned to the server homepage. | 게임 월드가 종료되고 있어 서버 첫 화면으로 돌아갑니다. |
| `INVITATIONS.Recheck` | Re-check Connectivity | 연결 다시 확인 |
| `MACRO.AuthoredBy` | by | 작성자 |
| `MACRO.APPROVAL.Approve` | Approve Macro | 매크로 승인 |
| `MACRO.APPROVAL.Required` | Macro "{name}" must be approved by a Gamemaster before you can execute it. | 매크로 "{name}"을(를) 실행하려면 먼저 게임 마스터의 승인이 필요합니다. |
| `MACRO.APPROVAL.Risk` | A malicious script could modify or delete any data the running user can access. Only approve code you have reviewed and understand. | 악성 스크립트는 실행한 사용자가 접근할 수 있는 모든 데이터를 바꾸거나 지울 수 있습니다. 직접 검토하고 이해한 코드만 승인하세요. |
| `MACRO.APPROVAL.Unapproved` | This script Macro must be approved by a Gamemaster before it can be executed by other users. | 이 스크립트 매크로는 게임 마스터가 승인해야 다른 사용자가 실행할 수 있습니다. |
| `MACRO.APPROVAL.UnknownAuthor` | an unknown User | 알 수 없는 사용자 |
| `MACRO.APPROVAL.Warning` | Approving Macro "<strong>{name}</strong>", authored by {author}, allows any user with permission to run its code in their own client, including Gamemasters, without further confirmation. | {author}이(가) 작성한 매크로 "<strong>{name}</strong>"을(를) 승인하면, 실행 권한이 있는 모든 사용자(게임 마스터 포함)가 더 묻지 않고 자기 클라이언트에서 이 코드를 실행할 수 있습니다. |
| `MACRO.FIELDS.approver.label` | Approver | 승인자 |
| `SERVER_SETTINGS.SSL.Content.Attempt` | Foundry Virtual Tabletop will first attempt to obtain a certificate from the Let's Encrypt 3rd party service. Browsers trust these certificates automatically so they are the preferred method for enabling SSL on your server. Obtaining these certificates requires that your instance is publicly reachable on port 80 which may not be possible in some circumstances. | Foundry Virtual Tabletop은 먼저 외부 서비스인 Let's Encrypt에서 인증서를 받으려고 시도합니다. 브라우저가 이 인증서를 자동으로 신뢰하므로 서버에 SSL을 켜는 가장 좋은 방법입니다. 이 인증서를 받으려면 서버에 외부에서 80번 포트로 접속할 수 있어야 하며, 환경에 따라 불가능할 수도 있습니다. |
| `SERVER_SETTINGS.SSL.Content.Fallback` | If a trusted certificate cannot be obtained, a self-signed certificate will be issued instead. This still encrypts the connection and still enables modern browser APIs, but browsers do not implicitly trust these certificates and will display a prominent warning for you and your players. This warning is safe to ignore. | 신뢰할 수 있는 인증서를 받지 못하면 자체 서명 인증서를 대신 발급합니다. 이때도 연결은 암호화되고 최신 브라우저 API를 쓸 수 있지만, 브라우저가 이 인증서를 자동으로 신뢰하지 않아 본인과 플레이어에게 눈에 띄는 경고가 표시됩니다. 이 경고는 무시해도 안전합니다. |
| `SERVER_SETTINGS.SSL.Content.Terms` | Requesting a certificate from Let's Encrypt requires that you agree to their <a href="https://letsencrypt.org/repository/">Subscriber Agreement</a>. Would you like to proceed? | Let's Encrypt에 인증서를 요청하려면 <a href="https://letsencrypt.org/repository/">가입자 약관(Subscriber Agreement)</a>에 동의해야 합니다. 계속하시겠습니까? |
| `SERVER_SETTINGS.SSL.ERRORS.CertificateGenerationFailed` | Certificate generation failed, consult your server logs for more details. | 인증서를 만들지 못했습니다. 자세한 내용은 서버 로그를 확인하세요. |
| `SERVER_SETTINGS.SSL.ERRORS.CouldNotBind` | Unable to answer the certificate authority's challenge because the request to bind to port 80 was rejected. | 80번 포트 사용 요청이 거부되어 인증 기관의 확인 요청(챌린지)에 응답할 수 없습니다. |
| `SERVER_SETTINGS.SSL.ERRORS.NoCandidates` | Unable to discover any candidate addresses for certificate generation. | 인증서를 만들 수 있는 주소 후보를 찾지 못했습니다. |
| `SERVER_SETTINGS.SSL.ERRORS.NoChallenge` | Let's Encrypt did not offer an http-01 challenge for the provided address. | Let's Encrypt가 이 주소에 대해 http-01 챌린지를 제공하지 않았습니다. |
| `SERVER_SETTINGS.SSL.ERRORS.PortUnreachable` | Port 80 is not reachable publicly. | 외부에서 80번 포트로 접속할 수 없습니다. |
| `SERVER_SETTINGS.SSL.ERRORS.ProxySSL` | This instance does not require an SSL certificate as it is already behind a reverse proxy that handles SSL. | 이 서버는 이미 SSL을 처리하는 리버스 프록시 뒤에 있어 SSL 인증서가 필요하지 않습니다. |
| `SERVER_SETTINGS.SSL.RenewalFailed` | Failed to renew the managed SSL certificate: {error} | 관리 중인 SSL 인증서를 갱신하지 못했습니다: {error} |
| `SERVER_SETTINGS.SSL.RenewalFailedInGame` | Failed to renew the managed SSL certificate. This will likely not cause any immediate issue, but you will need to Return to Setup at your convenience and attempt to generate a new certificate, or contact whoever manages your Foundry Virtual Tabletop instance. | 관리 중인 SSL 인증서를 갱신하지 못했습니다. 당장 문제가 생기지는 않겠지만, 편할 때 설정 화면으로 돌아가 새 인증서를 만들거나 Foundry Virtual Tabletop 서버 관리자에게 문의하세요. |
| `SERVER_SETTINGS.SSL.SelfSigned` | A certificate from Let's Encrypt could not be obtained, so a self-signed certificate was issued instead: {error} | Let's Encrypt 인증서를 받지 못해 자체 서명 인증서를 대신 발급했습니다: {error} |
| `SERVER_SETTINGS.SSL.Trusted` | A trusted certificate was obtained and will be renewed automatically. Restart the server to apply it. | 신뢰할 수 있는 인증서를 받았으며 자동으로 갱신됩니다. 적용하려면 서버를 다시 시작하세요. |
| `SERVER_SETTINGS.SSL.Unlock.Title` | Stop Automatic Renewal | 자동 갱신 중지 |
| `SERVER_SETTINGS.SSL.Unlock.Tooltip` | Stop managing this certificate automatically. | 이 인증서를 더 이상 자동으로 관리하지 않습니다. |
| `SERVER_SETTINGS.SSL.Unlock.Warning` | Foundry Virtual Tabletop currently manages this certificate and automatically renews it before it expires. If you continue, the certificate will be deleted and automatic renewal will stop, allowing you to manually manage your SSL certificates. Would you like to proceed? | 지금은 Foundry Virtual Tabletop이 이 인증서를 관리하며 만료 전에 자동으로 갱신합니다. 계속하면 인증서가 삭제되고 자동 갱신이 멈추며, SSL 인증서를 직접 관리하게 됩니다. 계속하시겠습니까? |
| `SETUP.BACKUPS.RestoreBackupConfirmCodeInvalid` | You must enter the exact code to confirm the backup restoration request. | 백업 복원을 확인하려면 코드를 정확히 입력해야 합니다. |
| `SETUP.BACKUPS.RestoreSnapshotConfirmCodeInvalid` | You must enter the exact code to confirm the snapshot restoration request. | 스냅샷 복원을 확인하려면 코드를 정확히 입력해야 합니다. |
| `JOIN.ErrorTooManyAttempts` | Too many failed login attempts for {user}. Please try again in a few minutes. | {user}의 로그인 실패가 너무 많습니다. 몇 분 뒤에 다시 시도하세요. |
| `REGION.FIELDS.hidden.label` | Hidden | 숨김 |
| `REGION.FIELDS.hidden.hint` | Hide the Region from players and deactivate its behaviors. | 플레이어에게서 이 구역을 숨기고 구역 동작을 멈춥니다. |
| `REGION.FIELDS.locked.label` | Locked | 잠금 |
| `REGION.FIELDS.locked.hint` | Prevent canvas interactions and palette edits, and hide the Region when visibility is set to show only unlocked Regions. | 캔버스 조작과 팔레트 편집을 막고, 표시 설정이 잠금 해제된 구역만 보이게 되어 있으면 이 구역을 숨깁니다. |
| `SIDEBAR.PLACEABLES.Categories.Player` | Player-Owned | 플레이어 소유 |
| `SIDEBAR.PLACEABLES.Categories.Gamemaster` | Gamemaster-Owned | 게임 마스터 소유 |
| `SIDEBAR.PLACEABLES.Meta.attachedToToken` | Attached to Token | 토큰에 연결됨 |
| `SIDEBAR.PLACEABLES.Meta.attachedToHiddenToken` | Attached to Hidden Token | 숨긴 토큰에 연결됨 |
| `SIDEBAR.PLACEABLES.Filter.Any` | Any | 상관없음 |
| `SIDEBAR.PLACEABLES.Filter.Yes` | Yes | 네 |
| `SIDEBAR.PLACEABLES.Filter.No` | No | 아니오 |
| `TABLE_RESULT.FIELDS.description.label` | Description | 설명 |
| `TILE.FIELDS.hidden.label` | Hidden | 숨김 |
| `TILE.FIELDS.hidden.hint` | Hide this Tile from players. | 플레이어에게서 이 타일을 숨깁니다. |
| `TOKEN.FIELDS.hidden.label` | Hidden | 숨김 |
| `TOKEN.FIELDS.hidden.hint` | Hide this Token from players. | 플레이어에게서 이 토큰을 숨깁니다. |
| `TOKEN.FIELDS.locked.label` | Locked | 잠금 |
| `TOKEN.FIELDS.locked.hint` | Prevent this Token from being moved on the canvas. | 캔버스에서 이 토큰을 옮기지 못하게 합니다. |
| `USER.FIELDS.password.label` | Player Password | 플레이어 비밀번호 |
| `USER.FIELDS.password.hint` | Changing this User's password will log out current sessions associated with it. | 이 사용자의 비밀번호를 바꾸면 이 사용자로 접속 중인 세션이 모두 로그아웃됩니다. |
| `USER.SHEET.HEADERS.PASS` | Password Change | 비밀번호 변경 |
| `USER.SHEET.PASSWORD.Current` | Password (Current) | 비밀번호 (현재) |
| `USER.SHEET.PASSWORD.New` | Password (New) | 비밀번호 (새) |
| `USER.SHEET.PASSWORD.Wipe.label` | Wipe | 지우기 |
| `USER.SHEET.PASSWORD.Wipe.hint` | Wipe the current password instead of setting a new one. | 새 비밀번호를 정하는 대신 지금 비밀번호를 지웁니다. |
| `USER.SHEET.Submit` | Save Player Configuration | 플레이어 설정 저장 |
| `USER.ACTIONS.releaseCharacter` | Release Character | 캐릭터 연결 해제 |

## 영어가 바뀐 키 (다시 번역)

| 키 | 새 영어 | 번역 |
|---|---|---|
| `CONTROLS.DrawingPolyP` | <span class="reference">Click + Drag</span> to start then <span class="reference">Click</span> to add points. <span class="reference">Right-Click</span> to remove the last point. <span class="reference">Double Click</span> to finish. | <span class="reference">클릭 + 드래그</span>로 시작한 다음 <span class="reference">클릭</span>해서 점을 추가합니다. <span class="reference">오른쪽 클릭</span>으로 마지막 점을 지웁니다. <span class="reference">더블 클릭</span>으로 끝냅니다. |
| `CONTROLS.Alt` | ALT | ALT |
| `FILES.CannotUpload` | Uploads to this folder are prohibited. Upload to your "assets" folder or another allowed location instead. | 이 폴더에는 업로드할 수 없습니다. "assets" 폴더나 업로드가 허용된 다른 위치에 올리세요. |
| `INVITATIONS.Internet` | Internet (IPv4) | 인터넷 (IPv4) |
| `SCENE.BackgroundScaleHint` | Use SHIFT + Scroll or SHIFT + Up Arrow and SHIFT + Down Arrow to adjust the scene scale. | Shift + 스크롤 또는 Shift + 위/아래 화살표로 장면 배율을 조정합니다. |
| `SCENE.GridResizeHint` | Use ALT + Scroll or ALT + Up Arrow and ALT + Down Arrow to adjust the grid size. | Alt + 스크롤 또는 Alt + 위/아래 화살표로 격자 크기를 조정합니다. |
| `SERVER_SETTINGS.SSL.Content.DoNotShare` | Take care that you do not share the generated private key file (ends with <code>-key.pem</code>) in your Config folder with anyone. | Config 폴더에 만들어진 개인 키 파일(<code>-key.pem</code>으로 끝남)을 다른 사람과 공유하지 않도록 주의하세요. |
| `SERVER_SETTINGS.SSL.Title` | Automatically Generate Certificate | 인증서 자동 생성 |
| `SERVER_SETTINGS.FIELDS.sslCert.hint` | Secure socket layer (SSL) must be configured in order to use certain modern browser features such as WebRTC (for audio & video features), or WebBluetooth (for bluetooth dice features). You may generate your own certificate and key file to enable SSL, or you can have one created for you automatically. Paths are absolute or relative to the Config subfolder in user data. See the <a href="https://foundryvtt.com/article/ssl/" target="_blank">SSL Certificates</a> article for more details. | WebRTC(음성·영상 기능)나 WebBluetooth(블루투스 주사위 기능) 같은 최신 브라우저 기능을 쓰려면 SSL(Secure Socket Layer)을 설정해야 합니다. 인증서와 키 파일을 직접 만들어 SSL을 켜거나, 자동으로 만들게 할 수 있습니다. 경로는 절대 경로이거나 사용자 데이터의 Config 폴더 기준 상대 경로입니다. 자세한 내용은 <a href="https://foundryvtt.com/article/ssl/" target="_blank">SSL 인증서</a> 글을 보세요. |
| `SETUP.NoSystemsMessage` | In order to create your first World, you must first install a <a class="system-install" data-query="" title="Game System">Game System</a>. Please take some time to browse available systems and choose one to install. | 첫 번째 월드를 생성하려면 먼저 <a class="system-install" data-query="" title="Game System">게임 시스템</a>을 설치해야 합니다. 시간을 내어 사용 가능한 시스템을 살펴보고 설치할 시스템을 하나 선택해 주십시오. |
| `PERMISSION.MacroScriptHint` | Allow users with this role to create, update, and delete JavaScript Macros that access the Foundry VTT API, and Execute Script Region Behaviors. | 이 역할의 사용자가 Foundry VTT API에 접근하는 자바스크립트 매크로를 만들고, 수정하고, 삭제하며, 스크립트 구역 동작을 실행할 수 있도록 허용합니다. |
| `SIDEBAR.COMPENDIUM.LABELS.Ownership` | Hidden to players | 플레이어에게 숨김 |

## en.json에서 사라져 ko.json에서도 삭제된 키

- `SERVER_SETTINGS.SSL.Content.Warning` — A self-signed certificate is a convenient way to add SSL encryption to your Foundry Virtual Tabletop instance and will allow you to benefit from modern browser APIs, however browsers do not implicitly trust self-signed certificates and will display a prominent warning message when you or other players attempt to connect to your instance.
- `SERVER_SETTINGS.SSL.Content.Ignore` — This warning is safe to ignore, and the connection will still be encrypted.
- `SERVER_SETTINGS.SSL.Content.Continue` — Would you like to proceed?
- `USER.SHEET.BUTTONS.SAVE` — Save Player Configuration
- `USER.SHEET.BUTTONS.RELEASE` — Release Character

## 그 밖에

- HTML 속성까지 번역돼 있던 것 고침: `CONTROLS.DrawingPolyP`·`CONTROLS.ClickOrClickDrag`(`class="참조"` → `reference`), `NUE.FirstLaunchBody`(`nue- tab` → `nue-tab`).
