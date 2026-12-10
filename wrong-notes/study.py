# 학습 모듈: 주제별 약점 정리 (HTML, 직접 작성한 내용)
TOPICS = [
 ("lang", "언어·음성 AI 서비스", "Lex, Polly, Comprehend, Transcribe, Translate, Kendra, HealthScribe"),
 ("metric", "평가 지표", "혼동 행렬, Precision/Recall, F1, AUC, BLEU"),
 ("sagemaker", "SageMaker 기능·배포", "Data Wrangler, Canvas, Feature Store, Ground Truth, 추론, 배포 전략"),
 ("mlbasic", "ML 기본 개념", "학습 유형, 문제 유형, 활성화 함수, 비전 과제"),
 ("genai", "Bedrock·생성형 AI", "Agents, Guardrails, Knowledge Bases, 요금 모드"),
 ("sec", "보안·책임 있는 AI", "공동 책임, 편향, 투명성 문서, 코드 보안"),
 ("data", "데이터 준비·과대적합", "증강, 대치, 리샘플링, 조기 종료"),
 ("vision", "비전(Rekognition)", "PPE, 콘텐츠 조정, 세그먼트 감지"),
 ("personalize", "Amazon Personalize", "레시피, 리소스 흐름, 탐색"),
 ("infra", "인프라·오케스트레이션", "DLAMI, EFA, Step Functions"),
]

STUDY = {}

STUDY["lang"] = """
<p class="lead">가장 많이 틀린 영역입니다. 서비스 이름은 알지만 <b>그 안의 기능 이름</b>(Lexicon, Slot elicitation, Targeted Sentiment, Call Analytics)에서 막혔습니다. 아래 표를 '키워드 → 기능'으로 외우세요.</p>
<h4>Amazon Lex 대화 흐름 (3문항 틀림)</h4>
<ol class="flow"><li><b>Intent</b><span>사용자의 목적 (피자 주문)</span></li><li><b>Utterance</b><span>인텐트를 부르는 예시 문장</span></li><li><b>Slot elicitation</b><span>빠진 슬롯(크기, 토핑)을 되묻기</span></li><li><b>Validation</b><span>대화 코드 훅 Lambda로 값 검증</span></li><li><b>Confirmation</b><span>"이대로 주문할까요?"</span></li><li><b>Fulfillment</b><span>이행 Lambda가 실제 주문 처리</span></li></ol>
<p class="note">인식 실패 → FallbackIntent. 노코드 설계 → Visual Builder. 음성 인식은 Lex에 내장.</p>
<h4>문제 키워드 → 정답</h4>
<div class="scroll"><table class="stack"><thead><tr><th>문제에 나오는 말</th><th>정답</th><th>헷갈리는 오답</th></tr></thead><tbody>
<tr><td>특정 단어 발음을 항상 바꾸기</td><td>Polly Lexicon</td><td>SSML(문장 단위 표현 제어)</td></tr>
<tr><td>가장 자연스러운 음성</td><td>Polly Generative &gt; Neural</td><td>Standard</td></tr>
<tr><td>립싱크, 읽는 단어 하이라이트</td><td>Polly Speech Marks</td><td>SSML</td></tr>
<tr><td>대상별 감정 (햄버거 긍정, 서비스 부정)</td><td>Comprehend Targeted Sentiment</td><td>Key Phrase, Topic Modeling</td></tr>
<tr><td>회사 고유 항목 추출 (부품 번호)</td><td>Comprehend Custom Entity Recognition</td><td>Custom Classification(문서 분류)</td></tr>
<tr><td>텍스트 PII 마스킹</td><td>Comprehend PII redaction</td><td>Macie(S3 스캔)</td></tr>
<tr><td>통화 녹음의 감정·침묵·끼어들기</td><td>Transcribe Call Analytics</td><td>Connect(플랫폼)</td></tr>
<tr><td>S3 문서 대량 번역</td><td>Translate Batch Translation</td><td>실시간·동기 번역</td></tr>
<tr><td>브랜드명 번역 고정</td><td>Translate Custom Terminology</td><td>Batch Translation</td></tr>
<tr><td>여러 저장소 문서 자동 인덱싱</td><td>Kendra Connectors</td><td>Glue Crawler</td></tr>
<tr><td>진료 대화 → 임상 노트</td><td>AWS HealthScribe</td><td>Transcribe Medical, Comprehend Medical</td></tr>
</tbody></table></div>
<h4>입력 → 출력으로 서비스 고르기</h4>
<div class="chips"><span>음성 → 텍스트: Transcribe</span><span>텍스트 → 음성: Polly</span><span>텍스트 → 인사이트: Comprehend</span><span>언어 → 언어: Translate</span><span>문서 이미지 → 텍스트·표·양식: Textract</span><span>질문 → 문서 속 답: Kendra</span><span>대화 → 챗봇: Lex</span></div>
"""

STUDY["metric"] = """
<p class="lead">7문항을 틀렸습니다. 대부분 <b>FP와 FN, Precision과 Recall의 방향</b> 문제입니다. 혼동 행렬 하나만 정확히 그릴 수 있으면 전부 풀립니다.</p>
<div class="cm"><div></div><div class="h">예측: 양성</div><div class="h">예측: 음성</div>
<div class="h">실제: 양성</div><div class="ok">TP<small>맞게 잡음</small></div><div class="bad">FN<small>놓침 · 2종 오류</small></div>
<div class="h">실제: 음성</div><div class="bad">FP<small>잘못 경보 · 1종 오류</small></div><div class="ok">TN<small>맞게 통과</small></div></div>
<p class="note">읽는 법: 뒤 글자(P/N) = 모델 예측, 앞 글자(T/F) = 그 예측이 맞았는지.</p>
<div class="scroll"><table class="stack"><thead><tr><th>지표</th><th>식</th><th>언제 중시</th></tr></thead><tbody>
<tr><td>Accuracy</td><td>(TP+TN) / 전체</td><td>클래스가 균형일 때만 믿을 수 있음</td></tr>
<tr><td>Precision</td><td>TP / (TP+FP)</td><td>잘못 경보하면 안 됨: 스팸 필터, 추천</td></tr>
<tr><td>Recall (=TPR, 민감도)</td><td>TP / (TP+FN)</td><td>놓치면 안 됨: 암, 사기, 이직 위험자</td></tr>
<tr><td>F1</td><td>2PR / (P+R)</td><td>둘 다 중요, 불균형 데이터</td></tr>
<tr><td>Specificity</td><td>TN / (TN+FP)</td><td>음성을 음성으로 맞히는 비율</td></tr>
<tr><td>AUC-ROC</td><td>TPR vs FPR 곡선 면적</td><td>임계값과 무관한 모델 비교 (0.5=무작위)</td></tr>
<tr><td>MSE·RMSE·MAE·R²</td><td>오차 크기</td><td>회귀 전용</td></tr>
</tbody></table></div>
<h4>생성형 AI 평가 지표</h4>
<div class="chips"><span>번역: BLEU</span><span>요약: ROUGE</span><span>예측 난이도: Perplexity(낮을수록 좋음)</span><span>의미 유사도: BERTScore</span><span>사람 평가: Bedrock Model Evaluation</span></div>
"""

STUDY["sagemaker"] = """
<p class="lead">SageMaker 하위 기능이 비슷해 보여서 틀렸습니다. 각 기능을 <b>ML 생애주기의 어느 단계인지</b>로 묶어 외우세요.</p>
<div class="scroll"><table class="stack"><thead><tr><th>단계</th><th>기능</th><th>한 줄 역할</th></tr></thead><tbody>
<tr><td>레이블링</td><td>Ground Truth / Ground Truth Plus</td><td>직접 운영 / AWS 전문 팀에 완전 위임</td></tr>
<tr><td>데이터 준비</td><td>Data Wrangler</td><td>시각적 탐색, 300개 이상 변환 (Canvas 안)</td></tr>
<tr><td>특성 저장</td><td>Feature Store</td><td>온라인(실시간) + 오프라인(훈련) 스토어</td></tr>
<tr><td>노코드 모델</td><td>Canvas</td><td>분석가용, Studio로 공유 가능</td></tr>
<tr><td>AutoML</td><td>Autopilot</td><td>여러 모델 자동 훈련·튜닝</td></tr>
<tr><td>사전 훈련 모델</td><td>JumpStart</td><td>FM과 솔루션 템플릿을 원클릭 배포·미세 조정</td></tr>
<tr><td>편향·설명</td><td>Clarify</td><td>훈련 전·후 편향 지표, SHAP 설명</td></tr>
<tr><td>MLOps</td><td>Pipelines, Model Registry</td><td>워크플로 자동화, 버전·승인 관리</td></tr>
<tr><td>운영 감시</td><td>Model Monitor</td><td>데이터·모델 품질 드리프트 감지</td></tr>
<tr><td>문서화</td><td>Model Cards</td><td>모델 용도·위험·평가 결과 기록</td></tr>
</tbody></table></div>
<h4>추론 방식 4가지</h4>
<div class="scroll"><table class="stack"><thead><tr><th>방식</th><th>단서</th><th>특징</th></tr></thead><tbody>
<tr><td>실시간</td><td>즉시, 밀리초</td><td>상시 엔드포인트</td></tr>
<tr><td>서버리스</td><td>간헐적 트래픽</td><td>유휴 비용 0, 콜드 스타트</td></tr>
<tr><td>비동기</td><td>큰 페이로드(1GB), 긴 처리(1시간)</td><td>큐 + 결과 S3, 0대로 축소 가능</td></tr>
<tr><td>배치 변환</td><td>데이터 세트 전체, 오프라인</td><td>엔드포인트 없음, S3 → S3</td></tr>
</tbody></table></div>
<h4>배포 전략</h4>
<div class="scroll"><table class="stack"><thead><tr><th>전략</th><th>사용자가 새 모델 응답을 받나</th><th>특징</th></tr></thead><tbody>
<tr><td>카나리 / A·B (프로덕션 변형)</td><td>일부(예: 10%)</td><td>가중치로 트래픽 분할, 점진 확대</td></tr>
<tr><td>섀도</td><td>아니요</td><td>복사 트래픽으로 예측만 비교</td></tr>
<tr><td>블루/그린</td><td>전환 후 전부</td><td>새 환경으로 전환, 롤백 쉬움 (전체·카나리·선형)</td></tr>
</tbody></table></div>
"""

STUDY["mlbasic"] = """
<p class="lead">문제가 <b>어느 축</b>(목적, 학습 방식, 아키텍처, 출력 형태)을 묻는지 놓쳐서 틀렸습니다. 먼저 축을 확인하세요.</p>
<div class="scroll"><table class="stack"><thead><tr><th>축</th><th>선택지</th></tr></thead><tbody>
<tr><td>목적</td><td>생성형(새 콘텐츠) vs 판별적(분류·예측)</td></tr>
<tr><td>학습 방식</td><td>지도(레이블 있음) · 비지도(레이블 없음) · 강화(보상) · 자기지도(FM 사전 훈련)</td></tr>
<tr><td>아키텍처</td><td>CNN(이미지) · RNN(순서 데이터) · Transformer(LLM) · Diffusion(이미지 생성) · GAN</td></tr>
<tr><td>출력 형태</td><td>숫자 → 회귀 · 범주 → 분류 · 레이블 없이 그룹 → 군집</td></tr>
</tbody></table></div>
<h4>비지도 학습 3가지</h4>
<div class="chips"><span>군집: K-Means, 고객 세분화</span><span>이상 탐지: Random Cut Forest, 사기 거래</span><span>차원 축소: PCA</span></div>
<h4>활성화 함수</h4>
<div class="chips"><span>ReLU: 은닉층 기본</span><span>Sigmoid: 0~1, 이진·다중 레이블</span><span>Softmax: 확률 합 1, 다중 클래스 출력층</span><span>Tanh: -1~1</span></div>
<h4>컴퓨터 비전 과제 (세밀도 순)</h4>
<ol class="flow"><li><b>이미지 분류</b><span>이미지 전체에 레이블 하나</span></li><li><b>객체 탐지</b><span>바운딩 박스 + 클래스</span></li><li><b>시맨틱 분할</b><span>모든 픽셀에 클래스</span></li><li><b>인스턴스 분할</b><span>같은 클래스라도 개체별로 구분</span></li></ol>
"""

STUDY["genai"] = """
<p class="lead">생성형 AI는 5문항만 틀렸지만 실제 시험의 52%(도메인 2, 3)를 차지합니다. 모의고사 3~10은 이 영역을 적게 냈으니 따로 보강이 필요합니다.</p>
<h4>Bedrock 구성 요소</h4>
<div class="scroll"><table class="stack"><thead><tr><th>기능</th><th>무엇을 하나</th><th>문제 단서</th></tr></thead><tbody>
<tr><td>Knowledge Bases</td><td>관리형 RAG (기본 벡터 DB: OpenSearch Serverless)</td><td>회사 문서 근거, 환각 감소, 최신 정보</td></tr>
<tr><td>Agents</td><td>다단계 작업, API 호출 (OpenAPI 스키마 + Lambda)</td><td>예약 처리, 시스템 연동, 작업 자동화</td></tr>
<tr><td>Guardrails</td><td>금지 주제, 콘텐츠·PII 필터, 근거 검사</td><td>특정 주제 거부, 안전 문구, 유해 콘텐츠 차단</td></tr>
<tr><td>Model Evaluation</td><td>자동·사람 평가로 모델 비교</td><td>어떤 모델이 가장 좋은가</td></tr>
<tr><td>Flows</td><td>프롬프트·KB·Lambda를 잇는 워크플로</td><td>생성형 AI 흐름 시각적 구성</td></tr>
<tr><td>미세 조정 / 계속 사전 훈련</td><td>레이블 데이터로 작업 특화 / 비레이블 도메인 데이터로 지식 확장</td><td>특정 형식·어조 / 의료·법률 용어</td></tr>
</tbody></table></div>
<h4>모델 맞춤화 비용 사다리 (싼 것부터)</h4>
<ol class="flow"><li><b>프롬프트 엔지니어링</b><span>제로샷, 퓨샷, 생각의 사슬</span></li><li><b>RAG</b><span>모델은 그대로, 외부 지식 주입</span></li><li><b>미세 조정</b><span>모델 가중치 변경</span></li><li><b>처음부터 훈련</b><span>가장 비싸고 느림</span></li></ol>
<h4>추론 파라미터와 요금</h4>
<div class="chips"><span>Temperature↑: 다양·창의적</span><span>Top-p / Top-k: 후보 토큰 범위</span><span>Max tokens: 길이와 비용</span><span>Stop sequence: 생성 중단 지점</span><span>온디맨드: 토큰당</span><span>배치: 대량 비동기, 할인</span><span>프로비저닝된 처리량: 1·6개월 약정, 커스텀 모델</span></div>
"""

STUDY["sec"] = """
<p class="lead">보안·거버넌스는 서비스 역할이 겹쳐 보이는 것이 함정입니다. <b>'누가, 무엇을, 어느 시점에'</b>로 구분하세요.</p>
<div class="scroll"><table class="stack"><thead><tr><th>질문</th><th>서비스</th></tr></thead><tbody>
<tr><td>코드 취약점, IDE 안 수정 제안</td><td>Amazon Q Developer (CodeGuru Security는 2025-11 종료)</td></tr>
<tr><td>배포된 EC2·ECR·Lambda 취약점</td><td>Amazon Inspector</td></tr>
<tr><td>S3 민감정보 발견</td><td>Amazon Macie</td></tr>
<tr><td>계정·네트워크 위협 탐지</td><td>Amazon GuardDuty</td></tr>
<tr><td>누가 어떤 API를 호출했나</td><td>AWS CloudTrail</td></tr>
<tr><td>리소스 설정이 규칙을 지키나</td><td>AWS Config</td></tr>
<tr><td>AWS 규정 준수 보고서 (SOC, ISO)</td><td>AWS Artifact</td></tr>
<tr><td>감사 증거 자동 수집</td><td>AWS Audit Manager</td></tr>
<tr><td>AWS AI 서비스의 용도·한계 공개</td><td>AI Service Cards</td></tr>
<tr><td>내 모델의 용도·위험 기록</td><td>SageMaker Model Cards</td></tr>
<tr><td>편향 측정, 예측 설명</td><td>SageMaker Clarify</td></tr>
<tr><td>낮은 신뢰도 예측 사람 검토</td><td>Amazon A2I</td></tr>
</tbody></table></div>
<h4>공동 책임 모델</h4>
<div class="two"><div><b>AWS: 클라우드의 보안</b><p>물리 서버, 네트워크, 하이퍼바이저, 관리형 서비스 소프트웨어, 기본 모델 호스팅</p></div><div><b>고객: 클라우드 안의 보안</b><p>데이터 암호화 설정(KMS), IAM 권한, 데이터 프라이버시, 프롬프트·출력 관리, 사용 사례별 편향 평가</p></div></div>
<h4>편향 종류</h4>
<div class="chips"><span>선택 편향: 표본이 모집단 대표 못 함</span><span>역사적 편향: 과거 차별이 데이터에</span><span>측정 편향: 수집 방법 자체의 오류</span><span>확증 편향: 사람의 인지 편향</span></div>
"""

STUDY["data"] = """
<p class="lead">'문제 상황 → 처리 기법' 짝만 외우면 되는 영역입니다.</p>
<div class="scroll"><table class="stack"><thead><tr><th>상황</th><th>기법</th></tr></thead><tbody>
<tr><td>결측치가 많음</td><td>대치(Imputation): 평균, 중앙값, 모델 예측</td></tr>
<tr><td>특성마다 값 범위가 다름</td><td>스케일링: 정규화(Normalization), 표준화</td></tr>
<tr><td>범주형 값</td><td>원-핫 인코딩</td></tr>
<tr><td>클래스 불균형</td><td>리샘플링: 오버샘플링(SMOTE), 언더샘플링, 클래스 가중치</td></tr>
<tr><td>이미지 데이터 부족</td><td>데이터 증강: 회전, 뒤집기, 자르기</td></tr>
<tr><td>검증 손실이 오르기 시작</td><td>조기 종료</td></tr>
<tr><td>훈련만 잘하고 테스트는 못함 (과대적합)</td><td>증강, 드롭아웃, L1/L2 정규화(Regularization), 단순화</td></tr>
<tr><td>둘 다 못함 (과소적합)</td><td>더 복잡한 모델, 특성 추가, 훈련 더 오래</td></tr>
<tr><td>운영 중 입력 분포가 바뀜</td><td>데이터 드리프트 → Model Monitor로 감지 후 재훈련</td></tr>
</tbody></table></div>
<p class="note">함정: Normalization(스케일링)과 Regularization(과대적합 억제)은 둘 다 '정규화'로 번역됩니다.</p>
"""

STUDY["vision"] = """
<p class="lead">사람·사물·장면을 다루는 사전 훈련 기능은 대부분 <b>Rekognition</b>입니다. 기능 이름까지 외우세요.</p>
<div class="scroll"><table class="stack"><thead><tr><th>기능</th><th>무엇을 찾나</th></tr></thead><tbody>
<tr><td>Labels (객체·장면·활동)</td><td>자동차, 사람, 해변, 달리기</td></tr>
<tr><td>Custom Labels</td><td>내 이미지로 훈련한 사용자 지정 클래스</td></tr>
<tr><td>Content Moderation</td><td>성인물, 폭력, 혐오 기호</td></tr>
<tr><td>PPE Detection</td><td>헬멧, 마스크, 장갑 착용 여부</td></tr>
<tr><td>Face detection / Face search</td><td>얼굴 속성, 얼굴 비교·검색</td></tr>
<tr><td>Face Liveness</td><td>실제 사람인지(사진·딥페이크 차단)</td></tr>
<tr><td>Text in image</td><td>사진 속 간판, 번호판 글자 (문서는 Textract)</td></tr>
<tr><td>Celebrity recognition</td><td>유명인 식별</td></tr>
<tr><td>Segment Detection (비디오)</td><td>샷 전환, 블랙 프레임, 컬러 바, 엔드 크레딧</td></tr>
</tbody></table></div>
<p class="note">비슷한 이름: Lookout for Vision(제품 결함), Monitron(설비 센서), Panorama(엣지 장치). Lookout for Vision과 Panorama는 지원 종료가 발표되었습니다.</p>
"""

STUDY["personalize"] = """
<p class="lead">4문항 모두 <b>레시피와 리소스 이름</b>이었습니다. 추천의 기준이 사람인지, 아이템인지, 주어진 목록인지를 먼저 보세요.</p>
<div class="scroll"><table class="stack"><thead><tr><th>상황</th><th>레시피</th><th>기준</th></tr></thead><tbody>
<tr><td>홈 화면 '당신을 위한 추천'</td><td>User Personalization</td><td>사용자</td></tr>
<tr><td>'이 상품과 비슷한 상품'</td><td>Similar Items (SIMS)</td><td>아이템</td></tr>
<tr><td>검색 결과·카테고리 목록 재정렬</td><td>Personalized Ranking</td><td>주어진 목록</td></tr>
<tr><td>지금 뜨는 상품</td><td>Trending Now</td><td>전체 사용자</td></tr>
<tr><td>가장 인기 있는 상품</td><td>Popularity-Count</td><td>전체 사용자</td></tr>
<tr><td>이 상품에 관심 가질 사용자 세그먼트</td><td>Item-Affinity, Item-Attribute-Affinity</td><td>아이템 → 사용자</td></tr>
</tbody></table></div>
<h4>리소스 흐름</h4>
<ol class="flow"><li><b>데이터 세트 그룹</b><span>Interactions, Users, Items</span></li><li><b>레시피</b><span>알고리즘 선택</span></li><li><b>솔루션</b><span>레시피 + 설정</span></li><li><b>솔루션 버전</b><span>훈련된 모델</span></li><li><b>캠페인</b><span>실시간 추천 API (또는 배치)</span></li></ol>
<div class="chips"><span>다양성↑: exploration weight</span><span>이미 산 상품 제외: 필터</span><span>특정 상품 일부 노출: 프로모션</span></div>
"""

STUDY["infra"] = """
<p class="lead">ML 인프라는 '이미지, 칩, 네트워크, 오케스트레이션' 네 갈래로 정리됩니다.</p>
<div class="scroll"><table class="stack"><thead><tr><th>필요</th><th>정답</th></tr></thead><tbody>
<tr><td>프레임워크가 설치된 EC2</td><td>Deep Learning AMI</td></tr>
<tr><td>프레임워크가 설치된 컨테이너</td><td>Deep Learning Containers</td></tr>
<tr><td>비용 효율 훈련 칩</td><td>AWS Trainium (Trn 인스턴스)</td></tr>
<tr><td>비용 효율 추론 칩</td><td>AWS Inferentia (Inf 인스턴스)</td></tr>
<tr><td>분산 훈련 노드 간 저지연 통신</td><td>Elastic Fabric Adapter</td></tr>
<tr><td>대규모 FM 훈련 클러스터</td><td>SageMaker HyperPod</td></tr>
<tr><td>여러 서비스 순차 실행 (서버리스)</td><td>Step Functions</td></tr>
<tr><td>ML 빌드·훈련·배포 자동화</td><td>SageMaker Pipelines</td></tr>
<tr><td>이벤트로 시작 (S3 업로드 등)</td><td>EventBridge, S3 이벤트 알림</td></tr>
</tbody></table></div>
"""
