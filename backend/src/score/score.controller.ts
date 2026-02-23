import { Controller, Get } from "@nestjs/common";

@Controller("score")
export class ScoreController {
  @Get()
  getScores() {
    return { scores: [], message: "Score endpoints - implementation pending" };
  }

  @Get("health")
  health() {
    return { status: "ok", service: "score" };
  }
}
