# 解答 7：设计一个简单的代码生成智能体及其记忆系统

## 智能体概览

**名称**：CodeBuddy - 项目级代码生成智能体

**目标**：基于用户的需求描述，在项目上下文中生成高质量、符合规范的代码

## 智能体架构

```
┌────────────────────────────────────────────┐
│              CodeBuddy Agent               │
│                                            │
│  ┌──────────────────────────────────────┐ │
│  │          Brain (LLM)                 │ │
│  │   接收需求 + 记忆 → 生成代码          │ │
│  └──────────┬───────────────────────────┘ │
│             │                              │
│  ┌──────────▼──────────────────────────┐  │
│  │         Memory System               │  │
│  │  ┌─────────────┐ ┌──────────────┐   │  │
│  │  │ Short-term   │ │  Long-term   │   │  │
│  │  │ Memory       │ │  Memory      │   │  │
│  │  └─────────────┘ └──────────────┘   │  │
│  └─────────────────────────────────────┘  │
│                                            │
│  ┌──────────────────────────────────────┐ │
│  │            Tools                     │ │
│  │  read_file | write_file | grep       │ │
│  │  execute_command | run_tests         │ │
│  └──────────────────────────────────────┘ │
└────────────────────────────────────────────┘
```

---

## 短期记忆构建

### 存储结构

```typescript
interface ShortTermMemory {
  // 当前会话信息
  sessionId: string;
  startedAt: Date;
  
  // 对话历史（最近N轮，保持在Token限制内）
  conversationHistory: Array<{
    role: 'user' | 'assistant' | 'tool';
    content: string;
    timestamp: Date;
  }>;
  
  // 当前任务上下文
  currentTask: {
    description: string;        // 用户在做什么
    targetFiles: string[];      // 涉及的文件
    completedSteps: Step[];     // 已完成的步骤
    pendingSteps: Step[];       // 待执行的步骤
    errors: ErrorRecord[];      // 遇到的错误
  };
  
  // 最近读取的文件缓存
  fileCache: Map<string, {
    content: string;
    lastRead: Date;
    relevantSections: string[];  // 当前任务相关的段落
  }>;
  
  // 工作状态
  workingState: {
    lastAction: string;
    lastActionResult: string;
    contextSummary: string;     // 当前上下文的压缩摘要
  };
}
```

### 短期记忆管理策略

```typescript
class ShortTermMemoryManager {
  
  // 添加对话记录
  addConversationTurn(role, content) {
    this.conversationHistory.push({ role, content, timestamp: Date.now() });
    this.pruneHistory();  // 防止超出Token限制
  }
  
  // 裁剪历史对话
  pruneHistory() {
    // 1. 保留最近的5轮对话（完整性）
    // 2. 对更早的对话生成摘要（压缩）
    // 3. 删除最老的冗余信息
    // 4. 确保总Token控制在预算内
  }
  
  // 添加文件到缓存
  cacheFile(filePath, content) {
    this.fileCache.set(filePath, {
      content,
      lastRead: Date.now(),
      relevantSections: this.extractRelevantSections(content)
    });
    this.evictLRU();  // 淘汰最久未用的
  }
  
  // 生成上下文摘要（用于超出限制时压缩）
  generateContextSummary() {
    return {
      taskProgress: "已完成2/5步骤，当前正在处理API路由",
      keyFindings: ["User模型已创建", "authService需要更新"],
      pendingIssues: ["密码加密方式待确认"]
    };
  }
}
```

---

## 长期记忆构建

### 存储结构

```typescript
interface LongTermMemory {
  // 项目知识
  project: {
    name: string;
    techStack: string[];
    directoryStructure: DirectoryNode;
    keyModules: ModuleInfo[];
    architectureDiagram: string;  // 文字描述的架构
  };
  
  // 编码规范
  conventions: {
    namingRules: Record<string, string>;
    codeStyle: string[];         // 从 .cursor/rules 提取
    patterns: string[];          // 项目中常用的设计模式
    forbiddenPractices: string[];// 禁止的做法
  };
  
  // 历史决策记录（ADR-like）
  decisions: Array<{
    id: string;
    date: Date;
    context: string;             // 当时面临什么问题
    decision: string;            // 做了什么决定
    reason: string;              // 为什么
    consequences: string;        // 后果/结果
  }>;
  
  // 用户偏好
  userPreferences: {
    preferredFrameworks: string[];
    codingStyle: string;         // FP vs OOP, concise vs verbose
    communicationStyle: string;  // 详细介绍 vs 简洁
    commonRequests: string[];    // 用户常做的请求
  };
  
  // 经验库
  experienceBase: Array<{
    taskType: string;            // 任务类型
    solution: string;            // 解决方案模板
    successRate: number;         // 成功率
    pitfalls: string[];          // 常见坑
  }>;
  
  // API/依赖知识
  apiKnowledge: {
    knownApis: Map<string, ApiSpec>;  // 项目依赖的API签名
    commonPatterns: Pattern[];        // 常用代码模式
  };
}
```

### 长期记忆管理策略

```typescript
class LongTermMemoryManager {
  
  // 初始化：从项目中提取知识
  async initialize(projectPath: string) {
    // 1. 读取项目文件结构
    this.project.directoryStructure = await this.scanProject(projectPath);
    
    // 2. 读取配置文件（package.json, tsconfig, .cursor/rules等）
    this.conventions = await this.extractConventions(projectPath);
    
    // 3. 读取现有代码，学习模式和风格
    this.project.keyModules = await this.analyzeModules(projectPath);
    
    // 4. 加载已有记忆（如果有）
    await this.loadFromDisk();
  }
  
  // 运行时更新
  async recordDecision(decision: Decision) {
    this.decisions.push(decision);
    await this.persist();  // 持久化
  }
  
  async learnFromExperience(task: Task, result: TaskResult) {
    this.experienceBase.push({
      taskType: task.type,
      solution: result.solution,
      successRate: result.success ? 1.0 : 0.0,
      pitfalls: result.errors.map(e => e.message)
    });
    
    // 更新成功率统计
    this.updateStatistics(task.type);
    
    await this.persist();
  }
  
  // 检索相关记忆
  retrieveRelevantMemory(task: Task): RelevantMemory {
    return {
      relevantDecisions: this.findRelevantDecisions(task),
      similarExperiences: this.findSimilarExperiences(task),
      applicablePatterns: this.findApplicablePatterns(task),
      userPreferences: this.userPreferences
    };
  }
  
  // 持久化到文件
  async persist() {
    await writeFile(
      '.claude/memory/long-term.json',
      JSON.stringify(this.serialize(), null, 2)
    );
  }
}
```

---

## 记忆在代码生成任务中的使用流程

```
1. 用户请求："创建一个用户注册API"

2. Agent检索记忆：
   短期记忆：
     - 当前对话历史
     - 已经修改的文件
     - 之前的错误和解决方案
   
   长期记忆：
     - 项目使用 Express + Prisma
     - API路由在 src/routes/ 下
     - 错误处理使用 AppError 类
     - 密码必须用 bcrypt 加密（安全规范）
     - 用户偏好：async/await 而非 .then()

3. Agent基于记忆生成代码：
   - 自动放在正确的目录（src/routes/auth.ts）
   - 自动使用正确的错误处理（AppError）
   - 自动使用 bcrypt（符合安全规范）
   - 使用 async/await（符合用户偏好）

4. Agent将本次经验存入长期记忆：
   - 新增了 auth 模块
   - 注册API的实现模式（可供后续登录API参考）
```

---

## 记忆的存储介质

| 记忆类型 | 存储介质 | 格式 | 写入时机 |
|---------|---------|------|---------|
| 对话历史 | 上下文中 | 文本 | 每轮对话 |
| 文件缓存 | JSON文件 | 结构化 | 每次读取文件后 |
| 项目知识 | `.claude/memory/project.json` | JSON | 项目初始化 + 重大变更时 |
| 编码规范 | 从`.cursor/rules`读取 | YAML/JSON | 每次对话开始时 |
| 决策记录 | `.claude/memory/decisions.json` | JSON | 重要决策后 |
| 用户偏好 | `.claude/memory/preferences.json` | JSON | 观察到新偏好时 |
| 经验库 | `.claude/memory/experience.json` | JSON | 任务完成后 |
